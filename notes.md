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
## Day 14: human check of the AI grader

I graded 15 rubric tasks (61 rubric points) myself, without seeing the AI grader's marks, then compared. We agreed on 61 of 61 points (100%), with no disagreements. The sample included one point the AI failed (eightd_02, point 4: requires verification of the corrective action), and I also marked it a fail.

Limitation: only one of the 61 points failed, so this mostly shows the grader does not fail good answers. It does not show that the grader catches missing content, since few failing answers were in the sample. One answer (eightd_01) was truncated at the original 2,000-token limit; I reran it at 6,000 and its score rose from 3/4 to 4/4. All results are single runs.