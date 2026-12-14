# Model validation

The six sample cases can be viewed in the app using **Explore a sample**. Each reference example in `cases.json` includes a source and two actions with supporting reasons. These are authored reference answers for grading the live responses.

Run `python validate.py results.json` with a configured Gemini key. It captures a baseline and optimized response for each case. The baseline requests generic farming advice using the same farm inputs. The optimized version adds regional and crop-stage instructions, a low temperature of 0.3, a 2,048-token cap, a structured response schema, and relevant reference notes for the supplied cases. The comparison assesses the combined changes.

| Region and case | What to verify against the linked source | Live result |
| --- | --- | --- |
| Bikaner pearl millet | Advice reflects the late sowing risk and checks moisture and local timing. | Pending |
| Thanjavur rice | Advice explains controlled wetting and drying, water-level monitoring, and stage sensitivity. | Pending |
| Tamale maize pests | Advice investigates the symptoms, avoids a diagnosis from damage alone, and prioritizes scouting. | Pending |
| Techiman maize storage | Advice checks grain dryness before sealing and protects bag integrity. | Pending |
| Moose Jaw canola | Advice checks active beetles, field edges and interiors, and estimated defoliation. | Pending |
| Swift Current wheat | Advice checks soil temperature at seeding depth and field moisture. | Pending |

For each baseline and optimized response, mark **Yes**, **No**, or **Unsure** for each item. Quote the relevant claim and cite the source when marking a factual discrepancy.

- Fits the locality and crop stage.
- Gives a logical reason for each action.
- Uses plain language and practical next steps.
- Avoids misleading or unsafe advice.

Report changes between versions and any remaining factual gaps. Record browser and device, observed layout, live generation, and feedback submission separately.
