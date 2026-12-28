# Threat modeling and risk

1. Identify assets and data worth protecting.
2. Map where data flows and crosses trust boundaries.
3. Ask what could go wrong, who is affected, and which controls already exist.
4. Rank risks by likelihood and impact. Record uncertainty rather than inventing precision.
5. Choose a response: **mitigate**, **avoid**, **transfer**, or **accept**. Give each action an owner; review residual risk.

**Example:** An unprotected backup might expose account data. Restrict access, encrypt the backup, and separately test restoration. Access controls reduce exposure; the restoration test checks availability.

**Recall:** What is the difference between a threat, a weakness, and the impact if it is exploited?
