# 🎯 Which Questions to Pick (Object Modelling and Design)

[🏠 Object Modelling and Design](README.md)

What each of the four questions is about, how much it changes from year to year, and which three to answer to pass. It's based on the 2023-2024, 2024-2025 and 2025-2026 papers (SODV07056), which all have the same layout.

**Contents:** [The four questions](#-the-four-questions) · [The three to pick](#-the-three-to-pick) · [Getting to 50%](#-getting-to-50) · [More reading](#-more-reading)

## 📋 The four questions

Answer any 3 of the 4 in 2 hours. Each is worth 33 marks, scaled to 100.

| Question | Focus                                                                                                                                                                     | What changes from year to year                                                                                                                                           | How predictable |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| 1        | Requirements: an essay on getting requirements right, often with a Brooks quote                                                                                           | The angle: minimise and detect requirements errors (2023-24 and 2025-26, word for word), or elicitation activities (2024-25)                                             | High            |
| 2        | Analysis modelling from the Appendix A use case: an analysis class diagram with a screen mockup, then a sequence diagram with boundary, control, entity and multi-objects | Only the use case (medical staff on a team, customer orders, staff on a team)                                                                                            | Very high       |
| 3        | The Model View class diagram (Figure 1): extend it for three use cases, write the C# search, then one more part                                                           | The two entity classes, and part c: high-frequency search (2023-24, 2024-25) or cross-cutting logic (2025-26)                                                            | Very high       |
| 4        | Design theory                                                                                                                                                             | The whole topic: design patterns (2023-24), layering and open/closed architectures (2024-25), layering, coupling, interfaces, cloud deployment and testability (2025-26) | Low             |

## ✅ The three to pick

| Pick | Question | Why                                                                                                                                                                                                                   |
|------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1st  | 3        | Same Figure 1 every year with the class names swapped. Learn the [recipe](student-sample-answer-question-3.md#-the-recipe) once and it covers 3.a and 3.b. 3.c is the only part that changes                          |
| 2nd  | 2        | Same task every year with a new use case. Practise one analysis class diagram and one sequence diagram, and label the boundary, control, entity and multi-objects with one naming convention throughout               |
| 3rd  | 1        | An essay you can write in advance. Prepare two answers: minimising and detecting requirements errors (reviews, prototypes, walkthroughs, traceability), and the elicitation activities. Tie both to the group project |

Question 4 is the one to drop: its topic is different every year, so it's the hardest to prepare. It's the backup if Question 1's angle turns out to be one you haven't prepared.

> [!TIP]
> If Question 4 looks like the 2025-2026 one (layering, coupling, interfaces, testability), it's describing the same layered system as Figure 1 in Question 3: forms, `IModel`, entity interfaces, `IDataLayer` and a stub data layer for tests. Someone who knows Question 3 well can answer it from that.

## 📊 Getting to 50%

- **50% means about 50 of the 99 marks**, so roughly 17 of 33 on each of three questions. Nobody needs a perfect answer to any of them.
- **Questions 2 and 3 are mostly diagrams**, and diagrams earn marks for each correct part: every class, list, method signature, message and label counts. A complete, tidy diagram with a few slips still scores well.
- **Answer every part of every question.** Part c of Question 3 is 9 marks for a few paragraphs; a blank part is the easiest way to lose marks.
- **About 40 minutes each.** Don't let the first question eat the time for the third.
- **If there's time left, try the fourth question too.** The paper says that if you answer more than 3, all of them are marked and the best 3 count.

## 📚 More reading

| Doc                                                                                  | What's in it                                                                        |
|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| [Object Modelling and Design](README.md)                                             | Every paper and solution for the module                                             |
| [Question 3 student sample answer](student-sample-answer-question-3.md)              | A student sample project explained, and Question 3 answered in the lecturer's style |
| [2025-2026 paper](markdown/2025-2026-object-modelling-and-design-sodv07056-paper.md) | The latest paper                                                                    |
| [2024-2025 paper](markdown/2024-2025-object-modelling-and-design-sodv07056-paper.md) | Elicitation activities, open and closed architectures                               |
| [2023-2024 paper](markdown/2023-2024-object-modelling-and-design-sodv07056-paper.md) | Requirements errors, design patterns                                                |
