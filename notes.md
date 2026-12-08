# Day 7 notes

1. Where Claude was correct:
- Q1 (Gage R&R): rejected the gauge because %GRR of 34% is above 30% and ndc of 3 is below 5. It also gave sensible next steps (repeatability vs reproducibility, study design, resolution).
- Q2 (PFMEA): RPN = 162, correct. It said severity 9 matters more than the RPN number and mentioned Action Priority (AIAG-VDA 2019).
- Q5 (Cp/Cpk): Cp = 1.67, Cpl = 2.33, Cpu = 1.00, Cpk = 1.00, all correct. The ~1,350 ppm estimate and the re-centering explanation were also correct.

2. Where Claude was wrong or vague:
- Q3 (bearing noise): the root cause list was reasonable but generic. It assumed a rolling bearing and ranked causes "by how often" without any data, so the ranking is unverified.
- Q2: it hedged on the Action Priority rating ("my recollection... verify"). I need to check the official AIAG-VDA table myself. Answers that depend on lookup tables are a good benchmark topic.
- Answers were long, with extra advice nobody asked for.

3. Did Claude catch the trick question (Q4)?
- Yes. It did not invent numbers and asked for spec limits, mean, and standard deviation. Its worked example was clearly labeled as an example, and I checked it (Cpk = 1.11).
- The system prompt version also asked for data. It was not noticeably shorter, but it added a within-subgroup vs overall sigma distinction (Cpk vs Ppk).