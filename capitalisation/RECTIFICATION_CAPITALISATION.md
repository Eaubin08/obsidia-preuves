# RECTIFICATION DE LA CAPITALISATION SCIENTIFIQUE (HISTORIQUE CONSERVÉ)

Les checkpoints historiques `capitalisation/P1/CP_0000.md` à `CP_0004.md` restent conservés en archive sans effacement. Les quatre rectifications suivantes s'appliquent à compter de cette passe :

1. **Séparation stricte `Harness_Inter_IA` vs `P1`** : les `142/142` tests de `run_prequalification.py` (`CAMP-LOT13-20261231T052219Z-0fee59`) appartiennent à `Harness_Inter_IA`, et non au runtime `P1` (`OBSIDIA_CONSOLIDATION_P1_TMP` / `obsidia-convergence`).
2. **Séparation des registres par chantier** : chaque chantier dispose de son propre répertoire et registre `capitalisation/<Chantier>/checkpoints_cumulatifs.json` (`Harness_Inter_IA`, `P1`, `Brody`, `Obsidure`, `Education`, `Universal_World_Graph`, `GPS_Defense_Aviation`).
3. **Interdiction de clôture tacite d'obligation** : aucune obligation n'est considérée comme résolue par simple omission dans un checkpoint ultérieur ; toute résolution exige une preuve explicite vérifiable.
4. **Suppression des empreintes symboliques** : les chaînes symboliques `"uncapped"` et `"cumulative_2118"` des anciens enregistrements sont remplacées par les empreintes SHA-256 binaires réelles sur 64 caractères hexadécimaux.
