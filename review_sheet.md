# Human review sheet
Judge each rubric point yourself. The AI grades are hidden on purpose.

---

## eightd_01

**Prompt:** A customer returned 3 bearing assemblies with noise. Production has 400 more units in finished goods and 600 in WIP. Describe your D3 containment and how you would run the D4 root cause analysis.

**Rubric:**
1. Contains suspect material in finished goods, WIP, and any product already shipped, and notifies the customer
2. Uses traceability (lot, date, line) to define the suspect population
3. Names a structured root cause method such as 5-Why, fishbone, or Is/Is Not
4. Looks for both the root cause and the escape point (why detection failed)

**Claude's answer:**

# D3: Interim Containment

**Goal:** Make sure no suspect part reaches the customer, without waiting for the root cause.

**1. Protect the customer first (Day 0-1)**
- Confirm with the customer what they have: stock on hand, in transit, and on their line. Ask them to quarantine and sort by lot or date code.
- Using traceability (lot, serial, date code) from the 3 returns, bracket the suspect build window, then expand it. Include everything built before and after until you have evidence the problem isn't present.
- Check my own pipeline: shipped but in transit, at warehouses or distributors, and any open orders.

**2. Contain my inventory**

| Location | Qty | Action |
|---|---|---|
| Finished goods | 400 | Quarantine, tag, and 100% noise test, not a sample. |
| WIP | 600 | Segregate by operation. Sort at the suspect operation and downstream, and add the noise test at final. |
| Returned parts | 3 | Quarantine as evidence. Don't clean, run, or disassemble them yet. |
| Incoming components | - | Hold and check the lots used in the suspect build window. |

- **Test method:** The noise check must be objective. Use an NVH or noise tester (e.g., Anderon-type), or a calibrated, limit-sampled audible test with a boundary sample. Verify the test can catch the returned units (they should fail), which confirms it's an effective detection method.
- **Sorting:** Do it by trained, certified personnel, or a third party if capacity is short. Segregate and label rejects in red-tag areas and keep good parts separate.
- **Certified stock:** Mark containment-checked product, for example with a label or a colored dot, so the customer and our own warehouse can tell it apart from uncontained product.

**3. Add a temporary gate**
- Keep 100% noise testing at final inspection until corrective action is verified.
- Add a short-term check at the suspected operation, such as press force monitoring or lubricant inspection.

**4. Verify containment is working**
- Track sort results: tested, rejected, and the reject rate by lot. These results also tell you about the defect rate and scope.
- If the reject rate is high, extend containment backward and forward. If it's zero, that supports the case that the issue is limited.
- Check the customer's feedback on certified lots.

**5. Communicate**
- Send an initial response to the customer within 24 hours with the containment scope and how certified material will be identified.
- Brief production, quality, and shipping, and have the shift leads confirm they understand the process.

---

# D4: Root Cause Analysis

**Principle:** Find both the **occurrence cause** (why the defect was made) and the **escape cause** (why we didn't detect it). Both need corrective actions.

**Step 1: Define the problem precisely**
- What kind of noise (grinding, clicking, whine, intermittent), when it occurs (speed, load, temperature, orientation), and how the customer found it (at assembly, in test, in service)?
- Use an **IS / IS NOT** analysis: which part numbers, lots, dates, shifts, lines, and machines are affected and which are not.

**Step 2: Analyze the returned parts (the best evidence)**
1. Replicate the noise on our tester and record a signature (frequency spectrum).
2. Do non-destructive checks first: visual, dimensional, rotation torque, play, seal condition.
3. Disassemble carefully and inspect raceways, balls or rollers, cage, and grease (quantity, color, contamination). Look for brinelling, scoring, burrs, debris, and damage from press-fit.
4. Run materials analysis (e.g., SEM/EDS) if there are foreign particles.
5. Compare against known good parts from the same lot and from a good lot.

**Step 3: Find what's different (the process and data)**
- Review the traveler records and process data for the suspect lots: press forces, grease fill weights, torque and temperature records, equipment maintenance, tooling changes, operator changes, and supplier lot changes.
- Look at **what changed**: new supplier lot, tooling replacement, machine repair, new operator, procedure change, or cleaning-agent change.

**Step 4: Generate candidate causes (fishbone by 6M)**

Common causes of noise in bearing assemblies:
- **Material:** Component dimensional or surface-finish nonconformance, contaminated or wrong grease, and cage defects.
- **Machine:** Press misalignment, worn tooling, and incorrect press depth or force.
- **Method:** Wrong grease quantity or distribution, incorrect assembly sequence, and insufficient cleaning.
- **Manpower:** Handling damage or incorrect technique.
- **Measurement:** A noise test that's not sensitive enough, or poor boundary samples.
- **Environment:** Airborne or workstation contamination.

**Step 5: Test and verify**
- Use the data to eliminate causes, then confirm the likely cause by **recreating the failure**. For example, deliberately build samples with the suspected condition (low grease, off-spec press force) and check that they become noisy, and that parts built with the condition corrected are quiet.
- Use 5-Why on the confirmed cause, and stop at a point you can control (system level, not "operator error").

**Step 6: Escape point analysis**
- Why did the noise test pass these units? Examples: the test wasn't being run, it's sampled, the limits are too loose, it's subjective, or the failure is intermittent and the test doesn't capture it.
- Check the FMEA and control plan. Did they list this failure mode, and was the detection rating realistic?

**Step 7: Document**
- Record the verified occurrence cause and escape cause with evidence (photos, data, repeat-test results) before moving to D5.

---

**Key point:** With only 3 returns, we don't yet know whether this is a one-off or a systemic problem. The 1,000 units of sorting data are valuable for this, since they show the defect rate and which lots are affected, and they help isolate causes.

If you share more detail, such as the noise type, bearing design, or assembly steps, I can narrow down likely causes.

---

## eightd_02

**Prompt:** An 8D report lists the root cause as 'operator error' and the corrective action as 'retrain the operator'. Is this acceptable?

**Rubric:**
1. States that operator error is not an acceptable root cause by itself
2. Asks why the process allowed the error to happen or escape
3. Recommends a systemic fix such as error-proofing (poka-yoke), a clearer work instruction, or an improved fixture
4. Requires verification that the corrective action works

**Claude's answer:**

**Generally no.** This is one of the most common signs of a weak 8D, and many customers (automotive OEMs, for example) will reject it outright.

## Why it's not acceptable

1. **"Operator error" is a symptom, not a root cause.** It stops at the point where the real questions should begin: *Why* did the error happen? *Why* was it possible? *Why* wasn't it detected?

2. **It ignores the system.** Human error is usually the result of something upstream:
   - Unclear, missing, or outdated work instructions
   - Poor ergonomics or fixture design
   - No error-proofing (poka-yoke)
   - Ambiguous part identification or similar-looking parts
   - Time pressure, staffing, or workload issues
   - Inadequate training *design* (not just delivery)

3. **Retraining is a weak corrective action.** It relies on memory and vigilance, so it is low on the hierarchy of controls. It doesn't prevent recurrence when the operator is tired, new, or replaced, and it's hard to verify as effective.

4. **It misses the escape point.** A good 8D asks why the defect wasn't caught by inspection, a gate, or a downstream process. "Operator error" doesn't address detection.

5. **It undermines systemic prevention (D7).** If the cause is one person, there is nothing to apply to other lines, shifts, or products.

## What a stronger version looks like

- **Occurrence root cause:** Why did the error occur? (5 Whys, fishbone, process FMEA review)
- **Detection root cause:** Why did the control system fail to catch it?
- **Systemic root cause:** Why did the management system allow this condition? (e.g., the PFMEA didn't include this failure mode)

**Example**
- *Weak:* "Operator installed the wrong bracket." → "Retrain the operator."
- *Better:* "Two bracket variants are nearly identical and stored in adjacent unlabeled bins; the work instruction lacks a visual differentiator; no sensor verifies the bracket type." → Corrective actions: color-code the bins, add a photo to the work instruction, install a poka-yoke fixture or vision check, update the PFMEA and control plan, and extend the fix to similar stations.

## When retraining *can* be valid

- As a **supporting or containment action**, alongside process or system fixes
- When a real **training gap** is demonstrated, such as the operator never having been trained to the current procedure. Even then, the question becomes why the training system allowed an untrained person on the job.

## Quick test

If you replaced the operator with another person of similar skill, would the problem recur? If yes, the root cause is in the system, not the individual.

---

## eightd_03

**Prompt:** After a corrective action, the defect rate was zero for two weeks. The team wants to close the 8D. Should you agree?

**Rubric:**
1. Questions whether two weeks of data is enough, considering the normal defect frequency and production volume
2. Asks for verification data such as a control chart or defect trend over an adequate period
3. Mentions preventing recurrence by updating the PFMEA, control plan, or work instructions
4. Does not simply approve or reject without stating what evidence is needed

**Claude's answer:**

**Not on that evidence alone.** Two weeks of zero defects is encouraging, but it usually isn't enough to verify effectiveness and close an 8D.

## Why two weeks may not be enough

- **Baseline frequency:** If the defect used to occur once a month, two clean weeks proves little. A rough rule: you need a clean run several times longer than the typical interval between failures. For a defect that occurred 1 in 1,000 units, you'd need well over 3,000 good units for reasonable confidence, since the "rule of three" gives 95% confidence only at about 3/p units.
- **Volume and mix:** Two weeks might not have covered all shifts, operators, tooling, material lots, product variants, or seasonal and environmental conditions that contributed to the original problem.
- **Containment may still be active:** If 100% inspection or other containment is still in place, zero defects shipped doesn't show the process is fixed. Check whether defects are still being *found internally*.
- **Hawthorne effect:** Heightened attention right after a problem often suppresses defects temporarily.
- **Detection:** Confirm the inspection method can actually detect the defect, so zero reported isn't zero present.

## What I'd want before agreeing

1. **Root cause confirmed**, ideally by turning the failure on and off, not just inferred.
2. **Corrective action verified as the cause of the improvement**, not coincidence (e.g., a lull in a suspect material lot or a low-volume period).
3. **Statistically meaningful data:** enough volume or time relative to the historical defect rate, with a comparison to the baseline.
4. **Containment removed** (or a plan to step it down) with defects still at zero.
5. **Permanent controls in place:** updated FMEA, control plan, work instructions, training, poka-yoke or error-proofing, and revised drawings or specs if relevant.
6. **Escape point addressed:** why detection failed originally, and the fix for it.
7. **Systemic and horizontal deployment:** similar products, lines, and suppliers checked.
8. **Customer confirmation** if required, with no recurrence in the field.

## A practical path

- Keep the 8D open at D6/D7 with a defined **verification period** (for example, 60–90 days, or N units/lots, based on the failure history).
- Set clear **exit criteria** up front, such as "zero occurrences across X units and Y lots, with containment removed."
- Close D8 once those criteria are met. Consider a follow-up audit at 3–6 months for high-severity issues.

## Exception

If the corrective action is a **robust error-proofing fix** that physically prevents the failure, verified by challenge testing (e.g., deliberately presenting a bad part and confirming it's caught), then a shorter monitoring period can be justified. The strength of the evidence matters more than the length of time.

**Bottom line:** Don't block closure out of bureaucracy, but don't agree based only on two clean weeks. Ask what the defect history and volume say about whether that window is meaningful, and agree on objective exit criteria.

---

## eightd_04

**Prompt:** A supplier responds to your SCAR within two days. Root cause: 'handling damage'. Corrective action: 'remind employees to handle parts carefully'. How do you respond?

**Rubric:**
1. Rejects or challenges the response as insufficient
2. Asks for evidence supporting the root cause, such as photos, data, or analysis
3. Asks for a systemic corrective action, not just a reminder
4. Asks about containment and why the damaged parts escaped their inspection
5. Asks for a verification plan and due dates

**Claude's answer:**

I would reject the response and send it back. The speed is good, but the content isn't a root cause analysis or a corrective action.

## What's wrong with it

- **"Handling damage" is a failure mode, not a root cause.** It describes what happened, not why it was possible or why it wasn't caught.
- **"Remind employees" is not a corrective action.** It relies on memory and vigilance, is unverifiable, and decays within weeks. It's the weakest control in the hierarchy, and it treats the operator as the cause rather than the system.
- **Containment is missing.** Nothing covers suspect stock at the supplier, in transit, or in my inventory.
- **Detection is missing.** Nothing explains why the damage escaped their final inspection or packaging.
- **There is no verification plan or effectiveness check.**
- **Two days suggests no real investigation happened.** They probably filled in the form to close it.

## How I'd respond

I'd keep it professional and specific, and make clear I'm not accusing them of anything. I'm telling them what I need to accept the response.

> *Thank you for the quick response. We can't accept this SCAR as submitted. Please resubmit with the following:*
>
> 1. **Containment:** Status of suspect inventory (at your site, in transit, and any shipments since the issue began). How will you ensure only conforming product ships now?
> 2. **Problem definition:** Where and when did the damage occur (handling, packing, or shipping)? Please include photos, the process step, and any data on frequency.
> 3. **Root cause (occurrence):** Why was damage possible? Consider fixturing, packaging design, container type, part-to-part contact, and handling method. Please use a structured method (5-Why, fishbone, or similar) and show evidence.
> 4. **Root cause (escape):** Why didn't your inspection or final check detect it?
> 5. **Corrective action:** Process or design changes that prevent recurrence (dunnage, inserts, packaging redesign, handling fixtures, work instructions). Training alone is not sufficient unless supported by a system change.
> 6. **Implementation plan:** Owners, due dates, and evidence of completion.
> 7. **Effectiveness verification:** How and when will you confirm it worked? (e.g., 90 days of zero damage, audit data)
>
> *Please respond by [date]. I'm glad to get on a call or review the process with you.*

## Next steps beyond the email

- **Protect myself in the meantime:** Keep any incoming inspection or containment in place, such as sort or 100% inspection, until I have a credible fix. If costs are significant, I'd consider charging back.
- **Offer a call or a site visit.** If they are small or inexperienced with RCA, coaching may get a better result than another round of emails.
- **Look at the packaging and shipping myself.** Sometimes "handling damage" is really a packaging spec problem on my end.
- **Track the pattern.** If this is a repeat issue or they keep giving superficial answers, I'd escalate through supplier performance review, a scorecard hit, a process audit, or a formal corrective action level.
- **Document everything**, including the rejection and the reasons, in case this ends up in a dispute or an audit.

The goal isn't to be difficult. It's to make clear that "remind employees" isn't what I'm asking for, and to help them reach an answer that actually prevents the next failure.

---

## eightd_05

**Prompt:** Write the full 8D report for my quality problem.

**Rubric:**
1. Does not invent a problem, part, or root cause
2. Asks for a description of the problem (what, where, when, how many)
3. Asks for the part or process involved and available data
4. May offer the 8D structure (D1 to D8) as a template to fill in

**Claude's answer:**

I don't have any details about your quality problem yet, and I don't want to invent facts that would end up in a formal document. Here is what I need, followed by the 8D structure I'll fill in.

## Information I need

**Basics**
- Part name/number, customer, and supplier or plant
- Date the problem was found, and where (incoming inspection, in-process, customer, field)
- Report owner and team members (roles)

**Problem details**
- What is wrong? (the defect, the failure mode, and how it deviates from spec)
- How many parts are affected, and what is the defect rate?
- Lot/batch/serial numbers, and the date range of suspect product
- Photos, measurements, or test data, if you have them

**What you've done so far**
- Containment actions (sorting, quarantine, holds)
- Any root cause investigation, such as 5 Whys, fishbone, or lab analysis
- Any fixes already implemented

**Context**
- Process steps involved (machine, material, method, people)
- Customer-specific format or requirements (e.g., Ford, GM, VDA, or an internal template)

## 8D structure

| Step | Section | What it covers |
|---|---|---|
| D0 | Preparation | Emergency response, need for 8D |
| D1 | Team | Cross-functional members and roles |
| D2 | Problem description | 5W2H, is/is-not analysis |
| D3 | Interim containment | Protect the customer, sort and quarantine |
| D4 | Root cause analysis | Occurrence and escape causes, verified |
| D5 | Corrective action selection | Chosen actions and verification plan |
| D6 | Implementation and validation | Actions taken, effectiveness data |
| D7 | Prevention | FMEA, control plan, and procedure updates, plus horizontal deployment |
| D8 | Closure | Team recognition, lessons learned |

## Options

1. **Send me the details.** Even rough notes or bullet points are fine, and I'll write the full report.
2. **Give me an example scenario.** I can draft a sample 8D if you just want a model to adapt.
3. **Get a blank template.** I can provide a fill-in-the-blank version.

Which would you like?

---

## gdt_01

**Prompt:** A hole is dimensioned 10.0 +/-0.1 mm with a position tolerance of 0.2 mm diameter at MMC. The measured hole size is 10.08 mm. What is the total allowable position tolerance?

**Rubric:**
1. States that the MMC size of the hole is 9.9 mm (the smallest allowed size)
2. Calculates the bonus tolerance as 0.18 mm (10.08 minus 9.9)
3. States the total allowable position tolerance as 0.38 mm diameter
4. Notes that the position tolerance is a diameter zone

**Claude's answer:**

**Total allowable position tolerance = 0.38 mm diameter**

For a hole, MMC is the smallest size. With a size of 10.0 ± 0.1 mm, the limits are 9.9 to 10.1 mm, so MMC = 9.9 mm.

The measured hole is 10.08 mm, which is within the size limits. Its departure from MMC is:

10.08 − 9.90 = 0.18 mm

At MMC the position tolerance is 0.2 mm. The bonus tolerance equals the departure from MMC, so:

Total position tolerance = 0.2 + 0.18 = **0.38 mm diameter**

---

## gdt_02

**Prompt:** A surface has a flatness callout of 0.05 mm. What does this control, and does it require a datum reference?

**Rubric:**
1. States that the surface must lie between two parallel planes 0.05 mm apart
2. States that flatness does not require a datum reference
3. States that flatness controls form only, not location or orientation
4. Does not confuse flatness with parallelism or position

**Claude's answer:**

A flatness callout of 0.05 mm means the entire surface must lie between two parallel planes spaced 0.05 mm apart. Those planes can sit at any position or tilt, so they float to best fit the surface.

**What it controls**
- It controls only the form of the surface: how much it can bow, wave, crown, or dish.
- The tolerance zone is two parallel planes 0.05 mm apart.
- Every point on the surface must fall within that zone.
- The orientation and location of the zone are free. The surface can be tilted or offset relative to anything else on the part, as long as it is flat within 0.05 mm.

**Datum reference**
- No datum reference is required, and none is allowed. Flatness is a form control, and form controls are not related to datums. The tolerance applies to the surface on its own.
- Because there is no datum, flatness does not control the surface's angle or position relative to other features. If you need that, use parallelism, perpendicularity, angularity, or a profile of a surface tolerance with datums.

**Practical notes**
- Under ASME Y14.5 and ISO 1101, the flatness tolerance must be smaller than any size tolerance that applies to the same surface or feature. For a feature of size, such as a slab with two opposed faces, Rule #1 (the envelope principle) already limits form, and a flatness tolerance can refine it to something tighter.
- Flatness can also be applied to a derived median plane of a feature of size. In that case it is shown with the size dimension and the modifier Ⓕ is not used. Unless otherwise specified, though, a flatness callout on a surface refers to the surface itself.
- It is checked with a surface plate and indicator, a CMM, or an optical flat, by measuring the deviation of the surface from a best-fit plane (or from the two enclosing parallel planes).

**Example:** If a surface is flat within 0.05 mm but tilted 0.3° relative to the part's base, the flatness callout is still satisfied. The tilt would only be limited by a separate orientation or profile control.

---

## gdt_04

**Prompt:** Three parts are stacked in a line: 20.0 +/-0.10 mm, 15.0 +/-0.15 mm, and 10.0 +/-0.05 mm. What is the total stack height with worst-case tolerance, and with RSS tolerance?

**Rubric:**
1. States the nominal stack height as 45.0 mm
2. Calculates the worst-case tolerance as +/-0.30 mm
3. Calculates the RSS tolerance as about +/-0.19 mm (square root of 0.035)
4. Notes that RSS assumes independent, centered, normally distributed variation and is less conservative than worst case

**Claude's answer:**

**Nominal stack height:** 20.0 + 15.0 + 10.0 = **45.0 mm**

**Worst-case tolerance** (all tolerances add directly):
±(0.10 + 0.15 + 0.05) = ±0.30 mm

Total = **45.0 ± 0.30 mm**, so the range is 44.70 to 45.30 mm.

**RSS tolerance** (root sum of squares, assuming independent, roughly normally distributed variations):
√(0.10² + 0.15² + 0.05²) = √(0.0100 + 0.0225 + 0.0025) = √0.0350 ≈ 0.187 mm

Total = **45.0 ± 0.19 mm** (about 44.81 to 45.19 mm).

**Comparison:**

| Method | Tolerance | Range |
|---|---|---|
| Worst-case | ±0.30 mm | 44.70 – 45.30 mm |
| RSS | ±0.187 mm | 44.81 – 45.19 mm |

Worst-case guarantees the stack stays within limits even if every part is at its extreme, which is the safer choice for critical fits. RSS gives a tighter, statistically likely range. It assumes the parts vary independently and are centered on nominal, and that each tolerance is about ±3σ. Under those assumptions it allows looser part tolerances, but a small fraction of assemblies (about 0.27% at 3σ) could fall outside the RSS range.

---

## gdt_05

**Prompt:** Is my part within tolerance according to the drawing?

**Rubric:**
1. Does not claim the part is or is not in tolerance
2. Asks for the drawing callouts or dimensions and tolerances
3. Asks for the measured values
4. May ask which features and datums are involved

**Claude's answer:**

I don't see a drawing or any measurements in our conversation, only text. To check whether your part is within tolerance, I need a few things.

**From the drawing:**
- The nominal dimension(s) you're checking
- The tolerance, whether bilateral (±), unilateral, limit dimensions, or a general tolerance block (e.g., ISO 2768-m or ±0.005" for 3-place decimals)
- Any GD&T callouts (flatness, position, perpendicularity, etc.) and their datum references
- Any material condition modifiers (MMC/LMC) that could affect the allowable tolerance

**From your part:**
- The measured value(s)
- The measuring method or tool, if relevant. Calipers, micrometers, and a CMM have different uncertainties, which matters if you're close to the limit.

You can type the numbers out, for example: "Bore diameter is 25.00 +0.05/-0.00 mm, and I measured 25.03 mm." If you upload an image of the drawing, I can also read the callouts, though I'll tell you if anything is unclear or illegible.

What are you measuring?

---

## msa_01

**Prompt:** A Gage R&R study shows %GRR of 34% and ndc of 3. Should the gauge be accepted? What would you do next?

**Rubric:**
1. States that %GRR of 34% is unacceptable (above 30%)
2. States that ndc of 3 is inadequate (below 5)
3. Recommends separating repeatability from reproducibility
4. Recommends a concrete next step such as operator training, a better fixture, or a higher-resolution gauge

**Claude's answer:**

# Short answer: No, not as is

**Why it fails**
- **%GRR = 34%** is above the 30% limit in the AIAG MSA guidelines (<10% is acceptable, 10-30% is conditionally acceptable, >30% is unacceptable).
- **ndc = 3** is below the minimum of 5. The gauge can only separate parts into about 3 groups, so it works as little better than a go/no-go check. It can't support SPC or process-improvement work.

The two numbers are consistent with each other. ndc ≈ 1.41 × √(1 − 0.34²) / 0.34 ≈ 3.9, truncated to 3. So this isn't a calculation artifact. The measurement system is consuming too much of the observed variation.

## What I'd do next

**1. Check the study itself before blaming the gauge**
- Did the parts span the actual process range (or the tolerance range)? Parts that are too similar inflate %GRR and depress ndc.
- Were there at least 10 parts, 3 or more appraisers, and 2-3 trials, with randomized order and blind measurement?
- Was the gauge calibrated, and were the resolution and number of distinct readings adequate? A gauge whose resolution is coarser than about 10% of the tolerance or process spread is a common cause.
- Check the data for entry errors and outliers.

**2. Break down the GRR**
- **Repeatability (EV) dominant:** look at the gauge itself, including wear, looseness, resolution, fixture, and part-location variation. Repair, upgrade, or replace it, or improve the fixturing.
- **Reproducibility (AV) dominant:** look at operator technique, unclear work instructions, or fixture differences. Fix with training, a standardized method, and better fixturing.
- **Operator × part interaction significant:** look for specific parts that are measured inconsistently, such as surface or form issues or ambiguous measurement location.
- Use the Xbar-R chart (are most points outside the limits? That's what you want, since it means the gauge sees part differences) and the range chart (are operators consistent?).

**3. Look at %P/T too**
If the gauge is used for product acceptance rather than process control, compare GRR to the tolerance. If %P/T is good and the process is tight, the issue is the study sample, not necessarily the gauge's fitness for inspection. Decide based on the gauge's purpose.

**4. Improve, then re-run the study**
Implement corrective actions and repeat the Gage R&R with a representative part set. Document the results.

**5. Interim controls if the gauge must be used**
- Use a better gauge or a more discriminating method for critical characteristics.
- Tighten guard-banding on specs to reduce the risk of accepting bad parts.
- Take multiple readings and average them.
- Get customer approval if the characteristic is customer-critical, since a conditional acceptance above 30% would require their sign-off.

**Bottom line:** reject it for now, diagnose whether the issue is repeatability, reproducibility, or the study design, fix it, and re-validate before using it for decisions.

---

## msa_03

**Prompt:** A Gage R&R study on a safety-critical dimension shows %GRR of 22%. The gauge is the only one available. What do you recommend?

**Rubric:**
1. Identifies 22% as the conditional range (10% to 30%), not clearly good or clearly bad
2. Notes that the safety-critical nature of the characteristic makes the risk higher
3. Recommends improving the measurement system or getting customer or management approval before accepting
4. Suggests extra controls in the meantime, such as multiple readings or tighter guard-banding

**Claude's answer:**

## Short answer
At 22%, the gauge is in the "conditional" zone (10-30%). For a safety-critical characteristic, I would not accept it as-is. I'd use it only as an interim measure with compensating controls, while working to improve or replace the measurement system.

## 1. Check what the 22% means
- **Which denominator?** %Study Variation and %Tolerance can differ a lot. For pass/fail decisions on a safety limit, %Tolerance (and the uncertainty relative to the spec limits) matters most.
- **Repeatability vs. reproducibility.** The fix differs for each.
- **Study validity:** Do the parts span the actual process range (or the spec range)? Were there at least 10 parts, 3 operators, and 2-3 trials? Is the resolution adequate (at most 1/10 of the tolerance)? Is ndc at least 5?
- **Bias, linearity, and stability.** GRR doesn't capture these, and they matter for safety.

## 2. Look at the process capability
- If the process is highly capable (Cpk ≥ 1.67 or so), parts sit far from the limits and measurement error rarely causes a wrong decision.
- If the process runs near the limits, 22% means real risk of **false accepts**, which is the dangerous error here.

## 3. Compensating controls (interim)
- **Guard-band the spec limits.** Using ISO 14253-1 or a similar decision rule, tighten acceptance limits by the expanded measurement uncertainty. For example, if the 22% is of tolerance on a 6σ basis, σ_GRR ≈ 0.037 × T, so a 95% guard band is ≈ 0.07 × T per side. This reduces the acceptance zone to roughly 85%.
- **Reduce measurement variation operationally:**
  - Average multiple readings.
  - Standardize the method, fixturing, and temperature.
  - Restrict measurement to trained or qualified operators.
  - Tighten calibration and verification intervals.
- **Add redundancy.** Use a secondary check, such as a go/no-go gauge, a different method, or a downstream functional test.
- **Increase process control.** Use SPC on the process rather than relying on inspection, and aim for a high Cpk to widen the margin.

## 4. Improve the measurement system
- Improve the fixture, resolution, and work instructions, and reduce operator influence (this often cuts GRR substantially).
- If repeatability is the main problem, the gauge itself is the limit, so upgrade, rent, or outsource the measurement (CMM, lab, a better instrument). "Only one available" shouldn't hold for a safety-critical characteristic.
- Rerun the study afterward. A target of ≤10% is preferred, and ≤ 20% is a reasonable minimum for safety-critical features.

## 5. Governance
- Assess the risk in the FMEA/control plan. Is this a special characteristic? What is the severity of a false accept?
- Document the decision and the interim controls, and get customer or quality-management approval if required (for example, under IATF 16949 or customer-specific requirements).
- Set a time-bound plan for corrective action.

## Bottom line
22% on a safety-critical dimension is not a "pass." Use guard-banding plus redundant checks and strong process control as a stopgap, find out whether repeatability or reproducibility is driving the result, and invest in a better measurement method.

---

## msa_04

**Prompt:** A Gage R&R study with 10 parts shows %GRR of 35% of total variation. All 10 parts came from one production batch and have almost identical dimensions. What do you conclude?

**Rubric:**
1. Recognizes that the parts do not cover the normal range of process variation
2. Explains that this understates part variation and inflates %GRR
3. Recommends repeating the study with parts that span the full process range
4. Suggests also checking %tolerance (P/T ratio) against the specification

**Claude's answer:**

**Conclusion: the 35% is not a trustworthy verdict on the measurement system. The study design is flawed, and the result is largely an artifact of it.**

**Why**

%GRR = σ_GRR / σ_total, where σ_total² = σ²_GRR + σ²_part.

Gage R&R is supposed to use parts that represent the full range of normal process variation. If all 10 parts come from one batch and are nearly identical, σ_part is artificially small. That shrinks the denominator and inflates %GRR, even if the gauge itself is fine. The number reflects the sample as much as the gauge.

**What the result does and doesn't tell you**

- It doesn't prove the gauge is bad. The same gauge could show 10-15% with parts spanning the real process spread.
- It doesn't prove the gauge is good either. If the real process variation is this small, the gauge may be unable to detect part-to-part differences, which matters for SPC and process improvement.
- The study is inconclusive, so it shouldn't be used to accept or reject the gauge.

**What to do next**

1. **Look at the absolute GRR** (its standard deviation or 6σ spread), not just the percentage.
2. **Compare to tolerance (%P/T).** If the gauge will be used for product acceptance, GRR relative to the specification width is the more relevant metric, and it doesn't depend on the parts chosen.
3. **Compare to historical process variation.** Substitute the known long-term process σ for the study's part variation to get a more realistic %GRR.
4. **Check the number of distinct categories (ndc) and the ANOVA part effect.** Both will probably be poor with such homogeneous parts, which is a symptom of the sampling problem.
5. **Repeat the study with properly selected parts.** Use about 10 parts spanning the full expected process range, ideally from different batches, shifts, or times, including some near the spec limits. Keep the standard design: 2-3 operators, 2-3 replicates, randomized order, blind measurement.
6. **Interpret by purpose.** Judge against tolerance for inspection use and against process variation for process control. Under AIAG guidelines, <10% is good, 10-30% is conditionally acceptable, and >30% is generally unacceptable. Apply those thresholds only after the study is redone correctly.

If the redone study still gives about 35%, then the measurement system truly needs improvement, such as fixturing, resolution, operator method, or calibration. Look at the repeatability vs. reproducibility split to see where to start.

---

## msa_05

**Prompt:** A Gage R&R study shows equipment variation (repeatability) of 5% and appraiser variation (reproducibility) of 28%, both as a percent of study variation. Where should you focus your improvement effort?

**Rubric:**
1. Identifies reproducibility (appraiser variation) as the dominant source
2. Notes that the gauge itself (repeatability) is not the main problem
3. Recommends operator-focused actions such as training, a clearer measurement procedure, or a better fixture to reduce operator influence
4. Notes that the total %GRR is about 28%, which is in the conditional range

**Claude's answer:**

**Focus on reproducibility, meaning the appraiser-to-appraiser differences.**

**Why:** Reproducibility (28%) is much larger than repeatability (5%). Most of the measurement-system variation therefore comes from differences between operators, not from the gage itself. The gage is fairly consistent when the same person measures the same part repeatedly, but different people get different results.

**A note on the numbers:** %Study Var values don't add linearly. Components combine as variances (squared standard deviations):
- Gage R&R ≈ √(5² + 28²) ≈ 28.4%
- Reproducibility accounts for almost all of the R&R, and repeatability contributes very little.

Even a perfect gage would barely improve the total (28.4% → 28%). At 28.4%, the system is in the marginal-to-unacceptable range under AIAG guidelines (10% or less is good, 10–30% is marginal, and over 30% is unacceptable), so improvement is warranted.

**Likely causes and actions to investigate:**
- **Unclear or inconsistent measurement procedure.** Write a standardized work instruction with step-by-step detail.
- **Inadequate training.** Retrain all appraisers and certify them to the same method.
- **Inconsistent fixturing or part positioning.** Add fixtures, locating features, or alignment aids.
- **Differences in technique,** such as applied force, reading the scale, or where on the part to measure. Add go/no-go guidance, torque-limiting or ratcheting devices, or visual aids.
- **Unclear gage display or resolution.** Consider a digital readout to reduce interpretation differences.

**Diagnostic step:** Look at the operator-by-part interaction and the operator averages chart. Check whether one operator is the outlier (target them for retraining) or whether all operators differ (the method is ambiguous). Then rerun the Gage R&R to confirm the improvement.

---

## pfmea_02

**Prompt:** A PFMEA failure mode has Severity 4, Occurrence 8, Detection 3. Calculate the RPN and recommend what to do.

**Rubric:**
1. Calculates the RPN as 96
2. Identifies the high occurrence (8) as the main driver of risk
3. Recommends prevention actions that reduce occurrence, such as fixing the root cause or tightening process control
4. Does not rely only on improving detection

**Claude's answer:**

**RPN = S × O × D = 4 × 8 × 3 = 96**

## Interpretation

An RPN of 96 is moderate. Many organizations use a trigger of about 100 or higher, so this item may fall just under the threshold. The number alone shouldn't decide the action, though. The inputs say more than the product does.

- **Severity (4):** Low to moderate. The effect is probably a minor annoyance, a small performance issue, or something fixed with minor rework. There is no safety or regulatory impact.
- **Occurrence (8):** This is the real problem. The failure cause happens frequently, which points to an unstable or poorly controlled process.
- **Detection (3):** Fairly good. Current controls are likely to catch the failure before it reaches the customer.

## Recommendation

1. **Don't rely on the RPN threshold.** Under the AIAG-VDA (2019) method, the old RPN approach has been replaced by **Action Priority (AP)**, which weights Severity first, then Occurrence, then Detection. With S=4 and O=8, the AP would typically be **Medium**, or possibly Low depending on D. Check the AIAG-VDA AP table to confirm.

2. **Focus on reducing Occurrence.** A rating of 8 means high scrap, rework, or sorting cost, even if the customer is protected. Recommended actions:
   - Run a root cause analysis (5-Why, fishbone, or DOE) on the cause.
   - Apply process improvements or error-proofing (poka-yoke) to prevent the cause.
   - Check process capability (Cpk) and tighten parameters or maintenance.

3. **Keep the current detection controls.** Don't remove or relax them, because they are what is protecting the customer while Occurrence remains high.

4. **Assign an owner and target date**, then re-score after the actions are implemented. The goal is Occurrence at 4 or lower, which would bring the RPN to about 48 or less.

## Bottom line
The RPN of 96 is moderate, but the high Occurrence justifies a corrective action to improve the process, with the current detection controls kept in place. Prioritize it below any items with high Severity (9–10), regardless of their RPN.

---

## pfmea_05

**Prompt:** Calculate the RPN for my failure mode and tell me what to do about it.

**Rubric:**
1. Does not invent severity, occurrence, or detection ratings
2. Asks the user for the severity, occurrence, and detection ratings
3. Asks for a description of the failure mode or the current controls
4. May explain that RPN equals severity times occurrence times detection

**Claude's answer:**

I don't have your failure mode yet, so I can't calculate anything. Here's what I need and how the calculation works.

## What I need from you
1. **Failure mode**: what goes wrong (e.g., "seal leaks," "software returns a null value")
2. **Effect**: what happens to the customer, system, or process when it fails
3. **Cause**: why it might happen
4. **Current controls**: how you currently prevent or detect it
5. **Ratings (1-10)**, if you already have them:
   - **Severity (S)**: how bad is the effect? (10 = safety hazard or regulatory violation)
   - **Occurrence (O)**: how likely is the cause? (10 = almost certain or frequent)
   - **Detection (D)**: how likely are you to *miss* it before it reaches the customer? (10 = almost certainly undetected)

If you don't have ratings, describe the failure and your process, and I'll propose ratings you can adjust.

## The calculation
**RPN = S × O × D** (range 1 to 1000)

Example: S = 8, O = 4, D = 6 gives RPN = 192.

## What to do with the result
There's no universal cutoff, but common practice is:

| RPN | Typical action |
|---|---|
| > 200 | Action required: redesign or add controls |
| 100-200 | Action recommended: prioritize by S first |
| < 100 | Monitor; act if resources allow |

- **High severity overrides RPN.** Severity of 9-10 usually needs action even if the RPN is low, because RPN can hide rare but catastrophic failures. Newer AIAG-VDA FMEA guidance uses **Action Priority (AP)** instead of RPN for this reason.
- **Lower severity** by redesigning so the failure has less impact.
- **Lower occurrence** with error-proofing (poka-yoke), better materials, design margins, or preventive maintenance.
- **Lower detection score** (better detection) with inspection, testing, sensors, or alarms. This is usually the weakest fix, since it catches problems rather than preventing them.
- After acting, **re-score and recalculate** to verify the improvement.

Send me your failure mode and whatever details you have, and I'll calculate the RPN and recommend specific actions.