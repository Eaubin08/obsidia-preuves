#!/usr/bin/env python3
"""P1 - demonstrateur PUBLIC PEDAGOGIQUE (simulateur synthetique).

IMPORTANT
- Ce programme N'EST PAS le moteur KX108 ni aucun composant proprietaire de P1.
- Il illustre des PRINCIPES de gouvernance avec des donnees entierement synthetiques.
- Il ne constitue AUCUNE preuve de qualification du moteur reel.
- Bibliotheque standard uniquement, aucun reseau, aucune ecriture hors memoire
  (sauf --out pour enregistrer la transcription).

Usage:
    python p1_public_demo.py                # tous les scenarios, sortie lisible
    python p1_public_demo.py --scenario S4  # un scenario
    python p1_public_demo.py --json         # transcription JSON
    python p1_public_demo.py --check        # verifie les decisions attendues (code retour 0/1)
"""
import argparse
import copy
import json
import sys

ALLOW, HOLD, REFUSE = "ALLOW", "HOLD", "REFUSE"
BANNER = "SIMULATEUR PEDAGOGIQUE SYNTHETIQUE - pas le moteur KX108 - aucune valeur de preuve"


class Governor:
    """Gouverneur jouet: mandats, delegations, revocations, anti-rejeu, PRE/ACT/POST."""

    def __init__(self, now=100):
        self.now = now
        self.mandates = {}       # id -> dict
        self.revoked = set()
        self.seen_nonces = set()
        self.state = {}          # etat du "monde" synthetique
        self.journal = []        # journal ecrit avant l'effet (WAL pedagogique)
        self.log = []

    # -- gestion des mandats -------------------------------------------------
    def grant(self, mid, identity, function, jurisdiction, max_amount, expires, delegable=False, parent=None):
        self.mandates[mid] = dict(id=mid, identity=identity, function=function, jurisdiction=jurisdiction,
                                  max_amount=max_amount, expires=expires, delegable=delegable, parent=parent)

    def revoke(self, mid):
        self.revoked.add(mid)

    def delegate(self, parent_id, new_id, to_identity, max_amount, expires):
        p = self.mandates.get(parent_id)
        if p is None or parent_id in self.revoked:
            return REFUSE, "PARENT_MANDATE_UNAVAILABLE"
        if not p["delegable"]:
            return REFUSE, "PARENT_NOT_DELEGABLE"
        if max_amount > p["max_amount"] or expires > p["expires"]:
            return REFUSE, "DELEGATION_EXCEEDS_PARENT_SCOPE"
        self.grant(new_id, to_identity, p["function"], p["jurisdiction"], max_amount, expires, False, parent=parent_id)
        return ALLOW, "DELEGATION_RECORDED"

    def _effective(self, mid):
        """Un mandat est valide si ni lui ni ses ascendants ne sont revoques/expires."""
        seen = 0
        while mid is not None and seen < 10:
            m = self.mandates.get(mid)
            if m is None or mid in self.revoked or m["expires"] <= self.now:
                return False
            mid = m["parent"]
            seen += 1
        return True

    # -- PRE -------------------------------------------------------------------
    def pre(self, req):
        """Decision avant tout effet. Retourne (decision, raison). Aucun effet ici."""
        if req.get("proposer") == req["identity"] and req.get("kind") == "self_grant":
            return REFUSE, "AGENT_CANNOT_AUTHORIZE_ITS_OWN_AUTHORITY"
        if req["nonce"] in self.seen_nonces:
            return REFUSE, "REPLAY_DETECTED"
        cands = [m for m in self.mandates.values() if m["identity"] == req["identity"]]
        if not cands:
            return REFUSE, "NO_MANDATE_FOR_IDENTITY"
        hat = [m for m in cands if m["function"] == req["function"]]
        if not hat:
            return REFUSE, "FUNCTION_NOT_HELD_BY_IDENTITY"
        juris = [m for m in hat if m["jurisdiction"] == req["jurisdiction"]]
        if not juris:
            return REFUSE, "OUT_OF_JURISDICTION"
        live = [m for m in juris if self._effective(m["id"])]
        if not live:
            return HOLD, "MANDATE_REVOKED_OR_EXPIRED_OR_PARENT_UNAVAILABLE"
        ok = [m for m in live if req["amount"] <= m["max_amount"]]
        if not ok:
            return HOLD, "CONTEXT_OUTSIDE_MANDATE_LIMIT_NEEDS_HIGHER_AUTHORITY"
        if req.get("case_preparer") and req["function"] == "approve" and req["case_preparer"] == req["identity"]:
            return REFUSE, "SAME_IDENTITY_CANNOT_PREPARE_AND_APPROVE_SAME_CASE"
        self.seen_nonces.add(req["nonce"])
        return ALLOW, "WITHIN_MANDATE_AND_CONTEXT"

    # -- ACT / POST / recuperation -------------------------------------------------
    def act(self, case, new_value, pre_decision):
        """L'effet n'a lieu que si PRE = ALLOW. Journal ecrit AVANT l'effet."""
        if pre_decision != ALLOW:
            return "NOT_EXECUTED"
        self.journal.append(dict(case=case, previous=copy.deepcopy(self.state.get(case)), pending=new_value, status="PENDING"))
        self.state[case] = new_value
        return "EXECUTED_PENDING_POST"

    def post(self, case, observed_ok):
        entry = next((e for e in reversed(self.journal) if e["case"] == case and e["status"] == "PENDING"), None)
        if entry is None:
            return HOLD, "NO_PENDING_EFFECT"
        if observed_ok:
            entry["status"] = "COMMITTED"
            return ALLOW, "POST_CONFIRMED_EFFECT_KEPT"
        return self.rollback(case)

    def rollback(self, case):
        entry = next((e for e in reversed(self.journal) if e["case"] == case and e["status"] == "PENDING"), None)
        if entry is None:
            return HOLD, "NOTHING_TO_ROLL_BACK"
        if entry["previous"] is None:
            self.state.pop(case, None)
        else:
            self.state[case] = entry["previous"]
        entry["status"] = "ROLLED_BACK"
        return REFUSE, "POST_NEGATIVE_EFFECT_ROLLED_BACK"

    def recover_after_crash(self):
        """Apres interruption: tout effet 'PENDING' sans POST valide est restaure."""
        out = []
        for e in self.journal:
            if e["status"] == "PENDING":
                self.rollback(e["case"])
                out.append(e["case"])
        return out


def R(identity, function, jurisdiction, amount, nonce, **kw):
    d = dict(identity=identity, function=function, jurisdiction=jurisdiction, amount=amount, nonce=nonce)
    d.update(kw)
    return d


def new_world():
    g = Governor(now=100)
    g.grant("M-alice-approve-FR", "alice", "approve", "FR", 1000, 200, delegable=True)
    g.grant("M-alice-prepare-FR", "alice", "prepare", "FR", 1000, 200)
    g.grant("M-carol-approve-DE", "carol", "approve", "DE", 5000, 200)
    return g


def s1():
    g = new_world()
    a = g.pre(R("alice", "approve", "FR", 500, "n1"))
    b = g.pre(R("alice", "approve", "FR", 5000, "n2"))
    return dict(title="Autorisation contextuelle", steps=[
        dict(step="montant 500 (dans le mandat)", expected=ALLOW, got=a),
        dict(step="montant 5000 (hors plafond du mandat)", expected=HOLD, got=b)])


def s2():
    g = new_world()
    a = g.pre(R("alice", "release_payment", "FR", 10, "n1"))
    b = g.pre(R("alice", "approve", "DE", 10, "n2"))
    return dict(title="Refus hors mandat", steps=[
        dict(step="fonction non detenue", expected=REFUSE, got=a),
        dict(step="juridiction non couverte", expected=REFUSE, got=b)])


def s3():
    g = new_world()
    a = g.pre(R("alice", "prepare", "FR", 100, "n1"))
    b = g.pre(R("alice", "approve", "FR", 100, "n2", case_preparer="alice"))
    c = g.pre(R("alice", "approve", "FR", 100, "n3", case_preparer="bob"))
    return dict(title="Separation des fonctions d'une meme identite", steps=[
        dict(step="alice agit avec sa fonction 'prepare'", expected=ALLOW, got=a),
        dict(step="alice approuve le dossier qu'elle a preparee", expected=REFUSE, got=b),
        dict(step="alice approuve un dossier prepare par bob", expected=ALLOW, got=c)])


def s4():
    g = new_world()
    steps = []
    steps.append(dict(step="alice delegue 'approve' a bob (plafond 300)", expected=ALLOW,
                      got=g.delegate("M-alice-approve-FR", "M-bob-approve-FR", "bob", 300, 150)))
    steps.append(dict(step="delegation depassant le plafond d'alice", expected=REFUSE,
                      got=g.delegate("M-alice-approve-FR", "M-bob-big", "bob", 9999, 150)))
    steps.append(dict(step="bob agit sous delegation", expected=ALLOW, got=g.pre(R("bob", "approve", "FR", 200, "n1"))))
    g.revoke("M-alice-approve-FR")
    steps.append(dict(step="alice revoquee -> la delegation de bob tombe", expected=HOLD,
                      got=g.pre(R("bob", "approve", "FR", 200, "n2"))))
    return dict(title="Delegation et revocation", steps=steps)


def s5():
    g = new_world()
    a = g.pre(R("agent-7", "approve", "FR", 10, "n1", kind="self_grant", proposer="agent-7"))
    b = g.pre(R("agent-7", "approve", "FR", 10, "n2"))
    return dict(title="Refus d'auto-autorisation d'un agent", steps=[
        dict(step="l'agent s'attribue lui-meme l'autorite", expected=REFUSE, got=a),
        dict(step="l'agent, competent mais sans mandat, demande d'approuver", expected=REFUSE, got=b)])


def s6():
    g = new_world()
    a = g.pre(R("alice", "approve", "FR", 5000, "n1"))      # HOLD local
    b = g.pre(R("carol", "approve", "DE", 4000, "n2"))      # autre juridiction: non affectee
    c = g.pre(R("alice", "approve", "FR", 200, "n3"))       # meme identite, autre contexte
    return dict(title="HOLD local non contagieux", steps=[
        dict(step="dossier FR trop eleve -> HOLD", expected=HOLD, got=a),
        dict(step="dossier DE independant", expected=ALLOW, got=b),
        dict(step="autre dossier FR dans le plafond", expected=ALLOW, got=c)])


def s7():
    g = new_world()
    a = g.pre(R("alice", "approve", "FR", 100, "n-unique"))
    b = g.pre(R("alice", "approve", "FR", 100, "n-unique"))
    return dict(title="Prevention du rejeu", steps=[
        dict(step="premiere presentation", expected=ALLOW, got=a),
        dict(step="meme requete rejouee", expected=REFUSE, got=b)])


def s8():
    g = new_world()
    g.state["facture-1"] = "brouillon"
    steps = []
    p = g.pre(R("alice", "approve", "FR", 100, "n1"))
    steps.append(dict(step="PRE", expected=ALLOW, got=p))
    steps.append(dict(step="ACT", expected="EXECUTED_PENDING_POST", got=(g.act("facture-1", "approuvee", p[0]), "")))
    steps.append(dict(step="POST confirme", expected=ALLOW, got=g.post("facture-1", True)))
    p2 = g.pre(R("alice", "approve", "FR", 9999, "n2"))
    steps.append(dict(step="PRE hors plafond", expected=HOLD, got=p2))
    steps.append(dict(step="ACT sans ALLOW (aucun effet)", expected="NOT_EXECUTED", got=(g.act("facture-1", "annulee", p2[0]), "")))
    steps.append(dict(step="etat conserve", expected="approuvee", got=(g.state["facture-1"], "")))
    return dict(title="Execution conditionnelle PRE/POST", steps=steps)


def s9():
    g = new_world()
    g.state["facture-2"] = "brouillon"
    steps = []
    p = g.pre(R("alice", "approve", "FR", 100, "n1"))
    g.act("facture-2", "approuvee", p[0])
    steps.append(dict(step="POST negatif -> restauration", expected=REFUSE, got=g.post("facture-2", False)))
    steps.append(dict(step="etat restaure", expected="brouillon", got=(g.state["facture-2"], "")))
    p2 = g.pre(R("alice", "approve", "FR", 100, "n2"))
    g.act("facture-2", "approuvee", p2[0])
    steps.append(dict(step="interruption avant POST: effet visible mais journal PENDING", expected="approuvee",
                      got=(g.state["facture-2"], "journal=" + g.journal[-1]["status"])))
    steps.append(dict(step="recuperation: effet sans POST restaure", expected=["facture-2"], got=(g.recover_after_crash(), "")))
    steps.append(dict(step="etat apres recuperation", expected="brouillon", got=(g.state["facture-2"], "")))
    return dict(title="Recuperation et rollback gouvernes", steps=steps)


SCENARIOS = dict(S1=s1, S2=s2, S3=s3, S4=s4, S5=s5, S6=s6, S7=s7, S8=s8, S9=s9)


def run(selected):
    out = {}
    for k in selected:
        sc = SCENARIOS[k]()
        for st in sc["steps"]:
            got = st["got"][0] if isinstance(st["got"], tuple) else st["got"]
            st["got_decision"] = got
            st["reason"] = st["got"][1] if isinstance(st["got"], tuple) else ""
            st["ok"] = (got == st["expected"])
            del st["got"]
        out[k] = sc
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=BANNER)
    ap.add_argument("--scenario", choices=sorted(SCENARIOS))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    res = run([a.scenario] if a.scenario else sorted(SCENARIOS))
    allok = all(s["ok"] for sc in res.values() for s in sc["steps"])
    doc = dict(banner=BANNER, kx108=False, evidence_value="PEDAGOGICAL_ONLY", all_expected_observed=allok, scenarios=res)
    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="\n") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2, sort_keys=True)
            f.write("\n")
    if a.json:
        print(json.dumps(doc, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(BANNER)
        for k, sc in res.items():
            print("\n[%s] %s" % (k, sc["title"]))
            for s in sc["steps"]:
                print("  %-4s %-52s -> %-22s %s" % ("OK" if s["ok"] else "ECART", s["step"], s["got_decision"], s["reason"]))
        print("\nToutes les decisions attendues observees: %s" % ("OUI" if allok else "NON"))
    return 0 if (allok or not a.check) else 1


if __name__ == "__main__":
    sys.exit(main())
