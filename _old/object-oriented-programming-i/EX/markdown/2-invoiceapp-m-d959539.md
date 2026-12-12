# 2_InvoiceApp

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File             | [![pdf] 2_InvoiceApp][p-link] | [![png]][png-link] | [![moodle]][m-link] |
|------------------|-------------------------------|--------------------|---------------------|
|                  | [![docx] Original][o-link]    |                    |                     |
| **Author**       | Mary  Giblin                  |                    |                     |
| **Created**      | Feb 28, 2018 - 14:07:00       |                    |                     |
| **Modification** | Feb 28, 2018 - 14:12:00       |                    |                     |
|                  |                               |                    |                     |

<!-- Reusable icon and file link references -->

[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=959539>
[o-link]: ../original/2-invoiceapp-m-d959539.docx
[p-link]: ../pdf/2-invoiceapp-m-d959539.pdf
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2-invoiceapp-m-d959539.md>

---

Invoice Application

1. Create a new class called InvoiceApplication

```text
CSEProject
└── src
    └── (default package)
        └── InvoiceApplication.java
```

1. Add the code below

```java
import java.util.Scanner;

public class InvoiceApplication
{
    public static void main(String[] args)
    {

        double subtotal = 100;
        double discountPercent= 0.2;
        double discountAmount = subtotal * discountPercent;
        double total = subtotal - discountAmount;
        // welcome the user to the program
        System.out.println("Welcome to the Invoice Total Calculator");
        System.out.println();   // print a blank line
          // display the discount amount and total
        System.out.println("Subtotal:          "+subtotal);
        System.out.println("Discount percent:  "+discountPercent);
        System.out.println("Discount amount:   "+discountAmount);
        System.out.println("Total:             "+total);
    }
}
```

1. Run the program and you should see the following output.

```text
Welcome to the Invoice Total Calculator

Subtotal:          100.0
Discount percent:  0.2
Discount amount:   20.0
Total:             80.0
```


---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
