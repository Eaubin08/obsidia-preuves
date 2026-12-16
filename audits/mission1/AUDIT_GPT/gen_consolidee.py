import csv
rows=list(csv.DictReader(open("MATRICE_PREUVES.csv",encoding="utf-8-sig")))
ann={
"01":("Brody cognition/sens","lecture documentaire","D"),
"02":("X88","X88_TOPOLOGIE_ANOMALIES.md; cardinalité 17101; 100 jeux; X88 HARD","B"),
"03":("COG02/X..","COG02_AUDIT_APPROFONDI.md (325/690 clos, HOLD)","C"),
"04":("X110","X110_X111_CHAINE_APPRENTISSAGE.md L222-225 codés en dur","C"),
"05":("X111","X110_X111_CHAINE_APPRENTISSAGE.md; H1/H2 REJECTED, découverte autonome HOLD","C"),
}
extra=["doc_justificatif","niveau_independance","execution_historique_rejouee","limite_consolidation","controle_ouvert"]
out=[]
for r in rows:
    d=r["dossier"][:2]; a=ann.get(d)
    doc=a[1] if a else "WORLD_PHYSIQUE_AUDIT.md / WP_RECONCILIATION_SPATIALE_42_97_VS_0_62.md" if d in("06","07","08","09","10") else "AUDIT_CONFIDENTIALITE.md / MATRICE_PREUVES.csv"
    r2=dict(r); r2["doc_justificatif"]=doc
    r2["niveau_independance"]="partielle (isolat commun: parseur, moteur, superviseur)" if d in("04","05") else "non évaluée"
    r2["execution_historique_rejouee"]="NON (lecture de sources / recalcul de données stockées)"
    r2["limite_consolidation"]="niveau et verdict de MATRICE_PREUVES.csv conservés; aucune montée sans preuve"
    r2["controle_ouvert"]="OUI" if r["verdict"] in("HOLD","BLOCKED","MISSING_SOURCE","PARTIAL") else "NON"
    out.append(r2)
f=list(rows[0].keys())+extra
w=csv.DictWriter(open("MATRICE_PREUVES_CONSOLIDEE.csv","w",encoding="utf-8-sig",newline=""),fieldnames=f);w.writeheader();w.writerows(out)
print(len(out)); import collections;print(collections.Counter(r["controle_ouvert"] for r in out))
