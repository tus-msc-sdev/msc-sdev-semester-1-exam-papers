# 6_InvoiceApp

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 6_InvoiceApp][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]    |                    |                     |
| **Author**       | Mary  Giblin                  |                    |                     |
| **Created**      | Feb 28, 2018 - 18:02:00       |                    |                     |
| **Modification** | Oct 5, 2020 - 10:00:00        |                    |                     |
|                  |                               |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959539>
[o-link]: ../original/6-invoiceapp-m-d959539.docx
[p-link]: ../pdf/6-invoiceapp-m-d959539.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/6-invoiceapp-m-d959539.md>

---

Invoice Application Version 2

1. Create a copy of your InvoiceApplicationV1 class and call it InvoiceApplicationV2

```text
(default package)
├── InvoiceApplication.java
├── InvoiceApplicationV1.java
└── InvoiceApplicationV2.java
```

1. Modify the code so that it continues to take input from the user y/n to continue or not.
2. The discount is determined based on the value of subtotal (>=500, discount is 0.25, >=200, discount is 0.2, >=100, discount is 0.1). For values less than 100 no discount is applied.
3. When the user is finished (enters ‘n’, calculate the number of invoices, average value and average discount as shown below.

```text
Welcome to the Invoice Total Calculator

Enter subtotal:   200
Discount percent: 0.2
Discount amount:  40.0
Invoice total:    160.0

Continue? (y/n): y

Enter subtotal:   600
Discount percent: 0.25
Discount amount:  150.0
Invoice total:    450.0

Continue? (y/n): y

Enter subtotal:   100
Discount percent: 0.1
Discount amount:  10.0
Invoice total:    90.0

Continue? (y/n): y

Enter subtotal:   50
Discount percent: 0.0
Discount amount:  0.0
Invoice total:    50.0

Continue? (y/n): n

Number of invoices: 4
Average invoice: 187.5
Average discount: 66.66666666666667
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
