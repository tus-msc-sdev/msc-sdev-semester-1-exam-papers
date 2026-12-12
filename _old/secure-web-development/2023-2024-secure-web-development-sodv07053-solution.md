# SODV07053 Secure Web Development: Winter Examinations 2023/2024: Solution

[Questions only](2023-2024-secure-web-development-sodv07053-paper.md)

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks. Total marks available on paper is 99. Marks will be scaled to 100 on correction.

## Question 1 [33 Marks]

### Question 1.a [16 Marks]

How does the MVC (Model-View-Controller) architecture decompose a web application into its three essential components: the model, the view and the controller?

Elaborate on each of these components and provide a diagram to depict their interactions.

### Answer 1.a

MVC splits an application by **responsibility**, so that data, presentation and request handling can be built, tested and changed separately (separation of concerns).

- **Model.** Holds the data and the business rules. It reads and writes the database, enforces data rules (validation, relationships) and knows nothing about HTML or HTTP. In CodeIgniter 4 it is a class in `app/Models` extending `CodeIgniter\Model`.
- **View.** Produces the output the user sees (HTML, JSON, email). It receives data from the Controller and displays it. It holds presentation logic only (loops, conditions, formatting). Output is escaped with `esc()`. In CI4 it is a file in `app/Views`.
- **Controller.** The co-ordinator. It receives the request (after routing and filters), validates the input, calls the Model, chooses the View and returns the response. It holds no SQL and no HTML. In CI4 it is a class in `app/Controllers`.

**Interaction**

1. The browser sends a request. The Router selects the Controller method.
2. The Controller asks the Model for data or tells it to change data.
3. The Model returns the result to the Controller.
4. The Controller passes the data to the View.
5. The View renders the page and the response goes back to the browser.

The View does not talk to the Model directly, and the Model never talks to the View.

```text
        +-----------+  1. request   +----------------+
        |  Browser  |-------------->|   Router       |
        +-----------+               +-------+--------+
              ^                             |
              |                             v
              |                     +----------------+
              |                     |  CONTROLLER    |
              |                     +---+--------+---+
              |            2. ask for   |        ^  3. data returned
              |               / change  v        |
              |                     +----------------+
              |                     |    MODEL       |<---> Database
              |                     +----------------+
              |                             |
              |            4. controller passes data on
              |                             v
              |  5. response         +----------------+
              +----------------------|     VIEW       |
                                     +----------------+
```

### Question 1.b [8 Marks]

What are four (4) benefits of employing the MVC architecture in the development of web applications?

### Answer 1.b

1. **Separation of concerns.** Data, logic and presentation are kept apart, so each part is easier to understand and change. A change to the page layout does not touch the database code.
2. **Parallel development.** Front-end developers work on Views while back-end developers work on Models and Controllers at the same time.
3. **Reuse.** One Model can serve many Views (web page, mobile page, JSON API). Views and Models can be reused across Controllers.
4. **Easier testing and maintenance.** Models and Controllers can be unit tested without a browser. Bugs are easier to locate because each class has one job.

Other acceptable benefits: multiple views of the same data, a standard structure that new developers recognise, and better security because validation and data access are in known places.

### Question 1.c [4 Marks]

Explain the advantages of CodeIgniter 4 (CI4) being a "Glue Framework" and offer reasons to determine whether a "Glue Framework" or a "Full-Stack Framework" is more preferable in web development.

### Answer 1.c

A **glue framework** is a loose collection of independent components that you combine ("glue") as needed. A **full-stack framework** supplies most of what an application needs in one tightly integrated package.

**Advantages of CI4 as a glue (loosely coupled) framework**

- Small footprint and fast. Only the components that are needed are loaded.
- Flexible. Components such as the database layer, validation or session can be used on their own or replaced with a Composer library.
- Easy to learn, with little configuration and few forced conventions.
- Developers keep control of the structure of the application.

**Which is preferable**

- A glue framework suits small and medium applications, tight hosting limits, or teams that want to choose their own libraries.
- A full-stack framework suits large applications and teams. Built-in, consistent components (ORM, authentication, queues) mean faster development and less integration work.
- The deciding factors are application size, team experience, time to deliver, performance needs and long-term maintenance.

*Note: CI4 is more usually described as a lightweight framework with a loosely coupled design. The answer follows the description given in the question.*

### Question 1.d [5 Marks]

What is an associative array in PHP? Provide a worked code example of creating and then accessing such an array to support your answer.

### Answer 1.d

An associative array stores **key => value** pairs, where the key is a string (or an integer chosen by the programmer) rather than an automatic 0, 1, 2 index. Values are found by key. PHP arrays are ordered maps, so one structure serves as a list, a dictionary or a nested table.

```php
<?php

// Create
$student = [
    'name'    => 'Aoife',
    'course'  => 'Software Development',
    'year'    => 3,
    'grades'  => ['SODV07053' => 72, 'SODV07052' => 65],   // nested associative array
];

// Add or change an element
$student['email'] = 'aoife@example.com';
$student['year']  = 4;

// Access
echo $student['name'] . PHP_EOL;                  // Aoife
echo $student['grades']['SODV07053'] . PHP_EOL;   // 72

// Test for a key before using it
if (array_key_exists('email', $student)) {
    echo $student['email'] . PHP_EOL;
}

// Loop
foreach ($student as $key => $value) {
    if (! is_array($value)) {
        echo $key . ': ' . $value . PHP_EOL;
    }
}
```

## Question 2 [33 Marks]

### Question 2.a [6 Marks]

The Hypertext Transfer Protocol (HTTP) is designed to enable communications between clients and servers. HTTP works as a request-response protocol between a client and server. Contrast the two most commonly used HTTP methods.

### Answer 2.a

The two most commonly used methods are **GET** and **POST**.

| Feature | GET | POST |
|---|---|---|
| Purpose | Retrieve a resource | Send data to the server to create or process |
| Data location | In the URL query string | In the request body |
| Visibility | Visible in the address bar, browser history, server logs and Referer header | Not visible in the URL |
| Length | Limited by URL length | No practical limit set by the method |
| Data type | Text only (URL encoded) | Text and binary (for example file uploads) |
| Safe and idempotent | Yes. Repeating it should not change server state | No. Repeating it may create duplicate records |
| Caching and bookmarking | Can be cached and bookmarked | Not cached by default and not bookmarkable |
| Security | Unsuitable for passwords or sensitive data | Better suited to sensitive data, but still needs HTTPS and CSRF protection |

GET is used to read data (for example `/products/12`). POST is used to submit forms, log in, upload files and change data.

### Question 2.b [6 Marks]

CodeIgniter 4 (CI4) is an example of a popular PHP framework. What is a framework and identify two other frameworks available to PHP developers.

### Answer 2.b

A **framework** is a reusable, tested set of code libraries and conventions that provides the structure and common features of an application (routing, database access, validation, sessions, security, templating). The developer writes the application-specific parts and the framework calls them, so the framework controls the overall flow ("inversion of control"). A framework differs from a library, which the developer calls when needed.

Benefits: faster development, consistent structure, built-in security features, easier maintenance, and community support.

Two other PHP frameworks: **Laravel** and **Symfony**. (CakePHP, Yii, Slim and Laminas are also acceptable.)

### Question 2.c [18 Marks]

Using 'Select and Update a Product Including an Image' Use Case as an example, discuss how the flow of control passes between the different components - i.e. Model (3 marks), View (3 marks) and Controller (3 marks) - of a CodeIgniter 4 (CI4) compliant application. Include relevant code snippets in your discussion.

Make reference to the validation and sanitizing of input as well as error handling. (3 marks)

Supplement your answer with a diagram. (6 marks)

### Answer 2.c

**Flow of control**

1. The administrator opens `/admin/products/12/edit` (GET). The Router sends it to `Products::edit(12)`.
2. The **Controller** asks the **Model** for product 12.
3. The Model returns the row. If it does not exist, the Controller throws a "not found" error.
4. The Controller passes the product to the **View**, which shows a form (with `form_open_multipart()`) filled with the current values and the current image.
5. The administrator changes the fields, optionally chooses a new image and submits (POST to `/admin/products/12`).
6. The Controller validates the text fields and the uploaded file.
7. If valid, the Controller moves the new image to storage, asks the Model to update the row (including the new file name) and removes the old image.
8. The Controller redirects to the product list with a success message (Post/Redirect/Get). If invalid, it redisplays the form with the errors and the entered values.

**Model (3 marks).** `ProductModel` selects the product (`find()`), updates it (`update()`), defines `$allowedFields` to stop mass assignment, and holds the validation rules. It returns data to the Controller and never produces HTML.

**View (3 marks).** `products/edit.php` shows the form with `csrf_field()`, the existing values with `esc()`, the current image, and any errors. It has no logic about data access.

**Controller (3 marks).** `Products` co-ordinates: it fetches, validates, handles the file, calls the Model and decides whether to redisplay the form or redirect.

**Validation, sanitising and error handling (3 marks)**

- Validate on the server: `required`, `max_length`, `decimal`/`numeric` for price, and for the file `is_image`, `mime_in`, `max_size`.
- Sanitise: use a random file name from `getRandomName()` (never the client name), cast the id to `int`, use only `$allowedFields`, bind parameters through the Model and escape output with `esc()`.
- Errors: validation errors go back to the form with `withInput()`. A missing product throws `PageNotFoundException`. File and database failures are caught, logged with `log_message()` and shown as a generic message. Production mode hides stack traces.

```php
// Routes
$routes->get('admin/products/(:num)/edit', 'Products::edit/$1');
$routes->post('admin/products/(:num)', 'Products::update/$1');

// Controller
public function edit(int $id)
{
    $product = (new ProductModel())->find($id);

    if ($product === null) {
        throw \CodeIgniter\Exceptions\PageNotFoundException::forPageNotFound();
    }

    return view('products/edit', ['product' => $product]);
}

public function update(int $id)
{
    $model   = new ProductModel();
    $product = $model->find($id);

    if ($product === null) {
        throw \CodeIgniter\Exceptions\PageNotFoundException::forPageNotFound();
    }

    $rules = [
        'name'  => 'required|max_length[100]',
        'price' => 'required|decimal',
        'image' => 'is_image[image]|mime_in[image,image/jpg,image/jpeg,image/png]|max_size[image,2048]',
    ];

    if (! $this->validate($rules)) {
        return redirect()->back()->withInput()->with('errors', $this->validator->getErrors());
    }

    $data = [
        'name'  => $this->request->getPost('name'),
        'price' => $this->request->getPost('price'),
    ];

    $file = $this->request->getFile('image');

    if ($file !== null && $file->isValid() && ! $file->hasMoved()) {
        $newName = $file->getRandomName();
        $file->move(WRITEPATH . 'uploads', $newName);
        $data['image'] = $newName;
        $old           = $product['image'];
    }

    try {
        $model->update($id, $data);

        if (isset($old) && is_file(WRITEPATH . 'uploads/' . $old)) {
            unlink(WRITEPATH . 'uploads/' . $old);
        }
    } catch (\Throwable $e) {
        log_message('error', $e->getMessage());

        return redirect()->back()->withInput()->with('errors', ['The product could not be saved.']);
    }

    return redirect()->to('/admin/products')->with('message', 'Product updated.');
}
```

```php
<!-- View: products/edit.php (fragment) -->
<?= form_open_multipart('admin/products/' . $product['id']) ?>
    <input type="text" name="name" value="<?= esc(old('name', $product['name'])) ?>">
    <input type="text" name="price" value="<?= esc(old('price', $product['price'])) ?>">
    <img src="<?= esc(site_url('image/' . $product['image'])) ?>" alt="Current image">
    <input type="file" name="image">
    <button type="submit">Update</button>
<?= form_close() ?>
```

**Diagram (6 marks)**

```text
 Administrator (browser)
      | 1. GET /admin/products/12/edit
      v
 +-----------+      +---------------------+
 |  Router   |----->| Filters (CSRF, auth)|
 +-----------+      +----------+----------+
                               v
                    +---------------------+  2. find(12)   +-------------+
                    |    CONTROLLER       |--------------->|   MODEL     |
                    |    Products::edit   |<---------------| ProductModel|<--> DB
                    +----------+----------+  3. product    +-------------+
                               | 4. pass product
                               v
                    +---------------------+
                    | VIEW  edit form     |----> HTML form to browser
                    +---------------------+
 Administrator submits form
      | 5. POST /admin/products/12 (fields + image file)
      v
                    +---------------------+
                    |    CONTROLLER       |-- 6. validate --+
                    |    Products::update |                 | invalid
                    +----------+----------+                 v
                               | valid          redisplay VIEW with errors
          7. move image, update()
                               v
                    +---------------------+
                    |      MODEL          |<--> DB
                    +----------+----------+
                               | 8. redirect to list with success message
                               v
                            Browser
```

### Question 2.d [3 Marks]

In your opinion, is the Model View Controller (MVC) pattern better suited towards web or desktop applications, and explain your reason.

### Answer 2.d

MVC is better suited to **web applications**.

- The request-response cycle maps naturally to it: a request arrives, a Controller handles it, the Model supplies data and a View is returned.
- HTTP is stateless, so each request is a clean cycle, which keeps components loosely coupled and easy to test.
- Front-end and back-end developers can work in parallel on Views and Models.
- Desktop applications are event driven and keep long-lived state, so the View and Model must update each other continuously. Variations such as MVP and MVVM suit them better.

## Question 3 [33 Marks]

### Question 3.a [17 Marks]

Injection flaws occur when untrusted data is sent to an interpreter as part of a command or query and remains the most common type of security threat to web applications.

Discuss in your answer-book, how an organisation could determine if their web application is vulnerable to an injection attack, and how they can prevent an attack from happening. (9 marks)

Discuss also, two (2) possible attack scenarios for this type of threat. (8 marks)

### Answer 3.a

**Determining whether the application is vulnerable (part of 9 marks)**

- **Source code review.** Find every place where user input (form fields, URL parameters, cookies, headers, uploaded file names) reaches an interpreter: SQL, OS commands, LDAP, XPath, NoSQL, or an expression language. Look for queries built by string concatenation.
- **Static analysis (SAST)** tools flag concatenated queries and unsafe calls such as `exec()`, `system()` and `eval()`.
- **Dynamic testing (DAST) and penetration testing.** Submit test input (`'`, `"`, `' OR '1'='1`, `;`, `--`) and watch for database errors, changed behaviour or time delays. Tools such as OWASP ZAP and sqlmap automate this.
- **Fuzzing** all inputs, and **automated tests** in the build pipeline. Review error messages and logs for signs of probing.

**Prevention (part of 9 marks)**

- Use **parameterised queries / prepared statements**, or an ORM or Query Builder that binds parameters. Never build queries by joining strings.
- **Validate input** on the server using an allow-list (type, length, format, range). Escape special characters for the specific interpreter where parameters cannot be used.
- Avoid calling the operating system shell. If it must be used, pass arguments as a list and use `escapeshellarg()`.
- **Least privilege:** the database account has only the rights the application needs (no `DROP`, no admin).
- Do not show database errors to users (production mode), log them instead.
- Keep software patched, and add a Web Application Firewall as an extra layer.

```php
// Vulnerable
$sql = "SELECT * FROM users WHERE email = '" . $_POST['email'] . "'";

// Safe: bound parameter
$user = $db->query('SELECT * FROM users WHERE email = ?', [$email])->getRow();

// Safe: Query Builder
$user = $db->table('users')->where('email', $email)->get()->getRow();
```

**Two attack scenarios (8 marks)**

*Scenario 1: SQL injection on a login form.* The code joins the email and password into a query. The attacker types `' OR '1'='1' --` in the email field. The query becomes `SELECT * FROM users WHERE email = '' OR '1'='1' --' AND password = ''`. The condition is always true and the password check is commented out, so the attacker is logged in as the first user, often an administrator. Using `UNION SELECT` in a search box, the attacker can also read other tables such as customers and card data.

*Scenario 2: OS command injection.* A "ping a host" page runs `shell_exec("ping -c 1 " . $_GET['host']);`. The attacker supplies `8.8.8.8; cat /etc/passwd`. The shell runs both commands and returns the contents of the file. The attacker can go on to download malware or open a reverse shell.

(NoSQL injection, LDAP injection and XPath injection are acceptable alternatives.)

### Question 3.b [16 Marks]

Outline your understanding of the following terms.

1. Denial of Service. (4 marks)
2. Digital Signatures. (4 marks)
3. Transport Layer Security. (4 marks)
4. Firewalls. (4 marks)

### Answer 3.b

**1. Denial of Service (4 marks)**

- An attack that aims to make a system or website unavailable to legitimate users.
- It overwhelms the server, network or application with traffic or requests, or exploits a flaw that exhausts resources (CPU, memory, bandwidth, connections).
- A Distributed DoS (DDoS) uses many compromised machines (a botnet), so blocking one source is not enough.
- Examples: SYN flood, HTTP flood, Slowloris, amplification attacks.
- Mitigation: rate limiting, load balancers, CDN and DDoS protection services, firewalls and traffic filtering, auto-scaling capacity.

**2. Digital Signatures (4 marks)**

- A cryptographic mechanism that proves who created a message or document, and that it has not been altered.
- The sender hashes the message and encrypts the hash with their **private key**. This is the signature.
- The receiver decrypts the signature with the sender's **public key** and compares it with their own hash of the message. A match proves the message is intact and came from the key holder.
- Provides **authentication**, **integrity** and **non-repudiation**.
- Public keys are trusted through certificates issued by a Certificate Authority. Uses: TLS certificates, code signing, signed documents and email.

**3. Transport Layer Security (4 marks)**

- A protocol that secures data between two systems (browser and server) over a network. It is the successor to SSL. HTTP over TLS is HTTPS.
- Provides **confidentiality** (encryption), **integrity** (message authentication codes) and **authentication** (the server certificate proves the server's identity).
- A **handshake** agrees the TLS version and cipher suite, the server presents its certificate, the client validates it against trusted Certificate Authorities, and a shared session key is agreed. Data is then encrypted with a fast symmetric key.
- Use TLS 1.2 or 1.3, redirect HTTP to HTTPS, enable HSTS, and renew certificates automatically.

**4. Firewalls (4 marks)**

- A security device or software that monitors and controls network traffic according to rules. It sits between a trusted network and an untrusted one such as the internet.
- Types: packet filtering, stateful inspection, application-layer (proxy) firewalls, and Web Application Firewalls (WAF) that inspect HTTP traffic for attacks such as SQL injection and XSS.
- Can be hardware or software, network or host based.
- Best practice is a default-deny rule set that only allows required ports and services.
- It is one layer of defence in depth and does not replace secure coding.

## Question 4 [33 Marks]

The Wild Atlantic Way is a tourism trail on the west coast, and on parts of the north and south coasts of Ireland. The following table represents the number of tourists who visited the Wild Atlantic Way from 2015 to 2019 and where they came from.

| | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|
| Australia | 140 | 151 | 155 | 159 | 145 |
| Canada | 183 | 203 | 225 | 244 | 221 |
| France | 496 | 524 | 539 | 547 | 560 |
| Germany | 631 | 651 | 667 | 784 | 665 |
| New Zealand | 84 | 91 | 97 | 99 | 98 |
| Poland | 82 | 86 | 91 | 93 | 102 |
| United Kingdom | 4,489 | 4,863 | 4,685 | 4,748 | 4,213 |
| United States | 1,201 | 1,366 | 1,576 | 1,804 | 1,820 |

In your answer-book, write code to achieve the following:

The code in the answers generates random values (50 to 500) as Question 4.a asks, so its output differs on each run. The worked results are calculated from the table printed in the paper.

### Question 4.a [8 Marks]

Represent the above information using an associative array. You can generate random values (between 50 and 500) to represent the visitor figures.

### Answer 4.a

An associative array: country maps to an associative array of year to visitors.

```php
<?php

declare(strict_types=1);

$years = [2015, 2016, 2017, 2018, 2019];

$countries = [
    'Australia', 'Canada', 'France', 'Germany',
    'New Zealand', 'Poland', 'United Kingdom', 'United States',
];

$visitors = [];

foreach ($countries as $country) {
    foreach ($years as $year) {
        $visitors[$country][$year] = random_int(50, 500);
    }
}
```

### Question 4.b [4 Marks]

Output the above information neatly within a HTML table.

### Answer 4.b

```php
echo '<table border="1" cellpadding="6" style="border-collapse:collapse; text-align:right;">';
echo '<tr><th>Country</th>';

foreach ($years as $year) {
    echo '<th>' . $year . '</th>';
}

echo '</tr>';

foreach ($visitors as $country => $figures) {
    echo '<tr><th style="text-align:left;">' . htmlspecialchars($country) . '</th>';

    foreach ($years as $year) {
        echo '<td>' . number_format($figures[$year]) . '</td>';
    }

    echo '</tr>';
}

echo '</table>';
```

### Question 4.c [7 Marks]

For each year - calculate and display the country with the least visitors. Display the year and the visitor value also. E.g., in 2015 Poland had the least visitors at 82.

### Answer 4.c

```php
foreach ($years as $year) {
    $leastCountry  = '';
    $leastVisitors = PHP_INT_MAX;

    foreach ($visitors as $country => $figures) {
        if ($figures[$year] < $leastVisitors) {
            $leastVisitors = $figures[$year];
            $leastCountry  = $country;
        }
    }

    echo 'In ' . $year . ' ' . $leastCountry . ' had the least visitors at '
        . $leastVisitors . '.<br>';
}
```

For the table in the paper:

| Year | Country | Visitors |
|---|---|---|
| 2015 | Poland | 82 |
| 2016 | Poland | 86 |
| 2017 | Poland | 91 |
| 2018 | Poland | 93 |
| 2019 | New Zealand | 98 |

### Question 4.d [6 Marks]

Calculate and display the total and average number of visitors for each country. The average must be formatted to 2 decimal places.

### Answer 4.d

```php
foreach ($visitors as $country => $figures) {
    $total   = array_sum($figures);
    $average = $total / count($figures);

    echo htmlspecialchars($country) . ': total ' . number_format($total)
        . ', average ' . number_format($average, 2) . '<br>';
}
```

For the table in the paper:

| Country | Total | Average |
|---|---|---|
| Australia | 750 | 150.00 |
| Canada | 1,076 | 215.20 |
| France | 2,666 | 533.20 |
| Germany | 3,398 | 679.60 |
| New Zealand | 469 | 93.80 |
| Poland | 454 | 90.80 |
| United Kingdom | 22,998 | 4,599.60 |
| United States | 7,767 | 1,553.40 |

### Question 4.e [8 Marks]

If (for any country) there was a year on year decrease in the number of visitors - output the country and the year in question and the amount of the decrease. E.g., Australia had 159 visitors in 2018 and 145 in 2019, therefore, Australia had a decrease of 14 in the number of visitors from 2018 to 2019.

### Answer 4.e

Compare each year with the year before it.

```php
foreach ($visitors as $country => $figures) {
    for ($i = 1; $i < count($years); $i++) {
        $previousYear = $years[$i - 1];
        $currentYear  = $years[$i];

        if ($figures[$currentYear] < $figures[$previousYear]) {
            $decrease = $figures[$previousYear] - $figures[$currentYear];

            echo htmlspecialchars($country) . ' had ' . $figures[$previousYear]
                . ' visitors in ' . $previousYear . ' and ' . $figures[$currentYear]
                . ' in ' . $currentYear . ', therefore a decrease of ' . $decrease
                . ' from ' . $previousYear . ' to ' . $currentYear . '.<br>';
        }
    }
}
```

For the table in the paper:

| Country | From | To | Decrease |
|---|---|---|---|
| Australia | 2018 (159) | 2019 (145) | 14 |
| Canada | 2018 (244) | 2019 (221) | 23 |
| Germany | 2018 (784) | 2019 (665) | 119 |
| New Zealand | 2018 (99) | 2019 (98) | 1 |
| United Kingdom | 2016 (4,863) | 2017 (4,685) | 178 |
| United Kingdom | 2018 (4,748) | 2019 (4,213) | 535 |

France, Poland and the United States have no year on year decrease.
