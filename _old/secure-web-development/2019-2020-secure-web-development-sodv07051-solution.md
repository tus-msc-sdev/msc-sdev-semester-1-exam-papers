# SODV07051 Secure Web Development: Spring Examinations 2019/2020: Solution

[Questions only](2019-2020-secure-web-development-sodv07051-paper.md)

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 HOURS

**Instructions:** Answer 3 questions. All questions carry equal marks. Total marks available on paper is 99. Marks will be scaled to 100 on correction.

## Question 1 - MVC & CodeIgniter [33 Marks]

### Question 1.a [22 Marks]

The Model-View-Controller (MVC) Design Pattern is much heralded as the "Right Way" to build web applications. At present there are more than a dozen PHP web frameworks based on the MVC pattern. CodeIgniter is one such framework.

Write a technical report detailing the following

(i) The fundamental concepts of MVC. (10 marks)

(ii) The benefits of building web application using the MVC design pattern. (6 marks)

(ii) The advantages of using CodeIgniter as a PHP framework. (6 marks)

### Answer 1.a

**Technical report: MVC and CodeIgniter**

**(i) The fundamental concepts of MVC (10 marks)**

MVC is a design pattern that divides an application into three parts with separate responsibilities. It was introduced for graphical interfaces and became the standard structure for web frameworks.

- **Model.** The data and the business rules. It reads and writes the database, applies rules and relationships, and is independent of the user interface. It does not know about HTML or HTTP.
- **View.** The presentation. It receives data and renders it (HTML, JSON, email). It contains only display logic.
- **Controller.** The co-ordinator. It receives the request, validates the input, calls the Model, selects the View and returns the response.
- **Separation of concerns.** Each part has one job and a defined interface to the others. The View never talks to the Model directly, and the Model never talks to the View.
- **Request flow on the web.** Browser request, Router, Controller, Model, Controller, View, response.
- **Loose coupling.** Parts can be replaced or changed independently, for example a new View for the same data.

```text
 Browser --request--> CONTROLLER --asks/updates--> MODEL <--> Database
    ^                      |  <------data-------------+
    |                      v
    +<----response----- VIEW
```

**(ii) Benefits of building web applications with MVC (6 marks)**

- Separation of concerns makes code easier to understand, change and maintain.
- Parallel development: designers work on Views while programmers work on Models and Controllers.
- Reuse: one Model can serve many Views (web, mobile, API).
- Easier testing: Models and Controllers can be unit tested without a browser.
- A standard structure that new developers recognise, and fewer places to look for bugs and security flaws.
- Multiple views of the same data can be provided and kept consistent.

**(iii) Advantages of using CodeIgniter as a PHP framework (6 marks)**

- **Small footprint and fast.** Lightweight core with good performance.
- **Easy to learn and well documented.** Little configuration and a gentle learning curve.
- **Works on ordinary shared hosting.** Few server requirements.
- **MVC support** with clear folders for Models, Views and Controllers, and flexible URI routing.
- **Built-in libraries and helpers:** database Query Builder, form validation, sessions, file upload, image manipulation, email, pagination and caching.
- **Security features:** input filtering, CSRF protection, output escaping (`esc()`), and bound query parameters against SQL injection.
- Loosely coupled design, so only the parts needed are used. Active community and CI4 supports namespaces, Composer and PHP 7+.

### Question 1.b [11 Marks]

Using the "Administrator Inserts a Product" Use Case as an example, discuss how the flow of control passes between the different components (e.g. Model, View and Controller) of a CodeIgniter application. Supplement your answer with a diagram

### Answer 1.b

**Flow of control**

1. The administrator opens the "Add product" page: `GET /admin/products/new`. The Router calls `Products::new()`. A Filter confirms the user is an administrator.
2. The **Controller** loads the **View** `products/new`, which shows the form (with `form_open_multipart()` and a CSRF field).
3. The administrator completes the form and submits it: `POST /admin/products`.
4. The Controller receives the data, validates it with the validation library and checks any uploaded image.
5. If it is invalid, the Controller redisplays the **View** with the errors and the entered values.
6. If it is valid, the Controller moves the image to storage and calls the **Model** (`ProductModel::insert()`). The Model saves the row (name, price, description, image file name) in the database.
7. The Model returns the result (the new id) to the Controller.
8. The Controller redirects to the product list (Post/Redirect/Get) with a success message. The list View is rendered with data fetched from the Model.

```php
// Routes
$routes->get('admin/products/new', 'Products::new');
$routes->post('admin/products', 'Products::create');

// Controller
public function create()
{
    $rules = [
        'name'  => 'required|max_length[100]',
        'price' => 'required|decimal',
    ];

    if (! $this->validate($rules)) {
        return redirect()->back()->withInput()->with('errors', $this->validator->getErrors());
    }

    (new ProductModel())->insert([
        'name'  => $this->request->getPost('name'),
        'price' => $this->request->getPost('price'),
    ]);

    return redirect()->to('/admin/products')->with('message', 'Product added.');
}
```

**Diagram**

```text
 Administrator (browser)
      | 1. GET /admin/products/new
      v
 +-----------+     +----------------------+
 |  Router   |---->| Filters (auth, CSRF) |
 +-----------+     +----------+-----------+
                              v
                   +----------------------+      2. load form
                   |      CONTROLLER      |-------------------> VIEW (empty form)
                   |  Products::new/create|                          |
                   +----+------------+----+                          v
                        ^            |                            Browser
   3. POST form data    |            | 4. validate
   ---------------------+            |
                         invalid     | valid
              redisplay VIEW <-------+------+
              with errors                   | 6. insert()
                                            v
                                   +----------------+
                                   |     MODEL      |<--> Database
                                   |  ProductModel  |
                                   +-------+--------+
                                           | 7. result (new id)
                                           v
                                   CONTROLLER --8. redirect--> product list VIEW
```

## Question 2 - MVC Frameworks & Security [33 Marks]

### Question 2.a [9 Marks]

Frameworks aid the construction of MVC compliant applications and come in two flavours - Glue or Full Stack. In your answer-book, discuss in detail any two advantages that the utilisation of a framework in the construction of a web application brings. Offer an opinion on which is more desirable - Glue or Full-Stack Frameworks.

### Answer 2.a

**Two advantages of using a framework**

1. **Faster development and code reuse.** The framework supplies tested components (routing, validation, database access, sessions, file upload, templating). Developers write business logic instead of rebuilding common features. This shortens delivery time and reduces cost and defects.
2. **Structure and security.** A framework enforces a consistent MVC structure and naming, so code is easy to find and maintain and new team members become productive quickly. It also includes security features (CSRF protection, output escaping, input validation, bound query parameters, secure sessions) that have been written and reviewed by many people, so they are generally safer than home-grown code.

**Opinion: glue or full stack**

- A glue framework combines separately chosen libraries and is flexible and light. A full-stack framework provides most components in one integrated package.
- **Opinion:** a full-stack framework is generally more desirable for business web applications. The components are designed to work together, behave consistently and are patched together, which gives faster development, less integration work and a smaller risk from mismatched libraries. A glue approach is better for small applications or where very specific components are required.

### Question 2.b [6 Marks]

In your opinion, discuss whether you feel the Model View Controller pattern is better suited towards web or desktop applications.

### Answer 2.b

MVC is better suited to **web applications**.

- The request-response cycle maps naturally to it: a request arrives, a Controller handles it, the Model supplies data and a View is returned.
- HTTP is stateless, so every request is a clean, self-contained cycle. This keeps the components loosely coupled and easy to test.
- Front-end and back-end developers can work in parallel on the Views and the Models and Controllers.
- The same Model can serve several Views (web page, mobile page, JSON API).
- Desktop applications are event driven and hold long-lived state. The View and Model must update each other continuously (for example a change in the Model must refresh several windows). Variations such as MVP and MVVM fit that style better. MVC can still be used on the desktop, but it is less natural.

### Question 2.c [6 Marks]

Discuss three consequences (positive or negative) of using MVC.

### Answer 2.c

1. **Positive: maintainability and reuse.** Because data, logic and presentation are separate, a change in one (for example a new page design) rarely affects the others, and Models can be reused by many Views.
2. **Positive: parallel development and testability.** Teams can work on the layers at the same time, and Models and Controllers can be unit tested without a user interface.
3. **Negative: extra complexity and overhead.** For a very small application MVC adds files, classes and indirection, and developers must learn the pattern. There is also a risk of a "fat controller" (business logic in the wrong place) or Views that contain too much logic, which defeats the purpose.

Other acceptable consequences: more files to manage, tight coupling between the View and the Controller or Model interface if not designed well, and a strong dependence on the framework's conventions.

### Question 2.d [12 Marks]

Security is fundamentally about securing the assets of a business. The foundations of security include Authentication, Authorization, Auditing, Confidentiality, Integrity and Availability. In your answer book discuss your understanding of any four of these terms. Include an example of each in your discussion.

### Answer 2.d

**Authentication.** Verifying that users are who they claim to be. Factors: something you know (password), have (phone, token) or are (fingerprint). *Example:* a user logs in with a password and then enters a one-time code from an authenticator app (two-factor authentication).

**Authorization.** Deciding what an authenticated user is allowed to do or see. Applied after authentication, using roles or permissions and the principle of least privilege. *Example:* a customer can view their own orders, while only an administrator can add or delete products. The server checks the role on every request.

**Auditing.** Recording who did what and when, so that actions can be traced, investigated and proven. *Example:* a log entry records that user `admin` changed the price of product 12 at 14:32 from the IP address shown, and failed login attempts are logged and reviewed.

**Confidentiality.** Ensuring that information is only available to those authorised to see it. Achieved by encryption and access control. *Example:* card details and passwords are encrypted or hashed, and data is sent over HTTPS so that it cannot be read in transit.

**Integrity.** Ensuring that data is accurate and has not been altered without permission. Achieved by hashes, digital signatures, checksums, validation and access control. *Example:* a digital signature or hash on a downloaded file shows whether it has been tampered with, and server-side checks stop a customer changing the price in a hidden form field.

**Availability.** Ensuring that systems and data are accessible when needed. *Example:* a shop uses load balancing, backups and DDoS protection so that the website stays up during a traffic flood or hardware failure.

(Any four are required. Authentication, Authorization, Confidentiality and Integrity are shown in the most detail above because they are the most commonly examined.)

## Question 3 - Security & Frameworks [33 Marks]

### Question 3.a [15 Marks]

The Open Web Application Security Project (OWASP) is an open community dedicated to enabling organizations to develop, purchase, and maintain applications that can be trusted. In 2017 OWASP listed Broken Authentication at number 2 of their 'Ten Most Critical Web Application Security Risks'

In your answer book, discuss the nature of this threat and also any measures an organisation could take to counteract it.

### Answer 3.a

**Nature of the threat**

Broken Authentication covers flaws in how an application confirms identity and manages sessions. It lets attackers compromise passwords, keys or session tokens, or exploit implementation flaws to assume other users' identities, temporarily or permanently. (In later editions of the Top 10 it is named "Identification and Authentication Failures".)

Typical weaknesses:

- Permits **credential stuffing** (lists of stolen username and password pairs) and **brute force** attacks because there is no lockout or rate limiting.
- Permits **weak, default or well-known passwords** such as `admin/admin` or `Password1`.
- Weak or ineffective password recovery ("what was your first pet?" questions).
- Passwords stored in **plain text** or with weak hashes (MD5, unsalted SHA-1).
- **No multi-factor authentication.**
- **Session ids exposed in the URL**, not rotated after login (session fixation), predictable, or not invalidated at logout and timeout.
- Credentials and session ids sent over **unencrypted** connections.

Impact: account takeover, theft of customer data, fraud and, if an administrator account is taken, compromise of the whole system. Regulatory penalties and loss of trust follow.

**Measures to counteract it**

- Implement **multi-factor authentication** wherever possible.
- Do not ship or deploy with default credentials.
- Enforce a **password policy**: minimum length (long passphrases), check new passwords against lists of breached and common passwords, and do not force arbitrary periodic changes.
- Store passwords as **salted hashes** with a slow algorithm (bcrypt, Argon2). In PHP use `password_hash()` and `password_verify()`.
- **Limit failed logins:** rate limiting, increasing delays or temporary lockout, CAPTCHA, and log and alert on failures.
- Use **generic error messages** ("invalid email or password") that do not reveal which part was wrong, including in the password reset process.
- Secure password reset with a single-use, time-limited token sent to the registered email.
- **Session management:** generate long random session ids on the server, never put them in the URL, regenerate the id at login, set idle and absolute timeouts, invalidate the session at logout, and set the `Secure`, `HttpOnly` and `SameSite` cookie flags.
- Use **TLS** (HTTPS) for the whole site.
- Use an established, tested authentication library or framework component instead of custom code.
- Test: security code review, penetration testing and automated checks.

```php
// Store and check a password
$hash = password_hash($plainPassword, PASSWORD_DEFAULT);

if (password_verify($plainPassword, $hash)) {
    session()->regenerate();            // new session id after login
    session()->set('user_id', $userId);
}
```

### Question 3.b [10 Marks]

From a security perspective, data sent "in the clear" over HTTP is vulnerable. Discuss how transport layer security can be achieved for web applications. In your answer, discuss how the approach you suggest can best be realised.

### Answer 3.b

Plain HTTP sends data as readable text, so anyone on the path (public Wi-Fi, a router, an ISP) can read it (eavesdropping), alter it (man in the middle) or impersonate the server.

**Transport Layer Security (TLS)** protects the connection. HTTP over TLS is **HTTPS**. It provides:

- **Confidentiality:** data is encrypted.
- **Integrity:** tampering is detected.
- **Authentication:** the server certificate proves the identity of the server.

**How it is achieved**

1. Obtain a **digital certificate** for the domain from a trusted Certificate Authority (for example Let's Encrypt, which is free and automated, or a commercial CA).
2. **Install the certificate and private key** on the web server or load balancer and enable HTTPS on port 443. Protect the private key with strict file permissions.
3. At connection time the **TLS handshake** takes place: the client and server agree a protocol version and cipher suite, the server presents its certificate, the client validates it against its trusted CAs, and a shared session key is agreed. Data is then encrypted with that symmetric key.

**How it can best be realised**

- Allow only **TLS 1.2 and 1.3**. Disable SSL and TLS 1.0 and 1.1. Use strong cipher suites with forward secrecy.
- **Redirect all HTTP to HTTPS** and enable **HSTS** (`Strict-Transport-Security`) so browsers only use HTTPS.
- Use HTTPS for the **whole site**, not only the login page. Avoid mixed content.
- Set the **Secure** and **HttpOnly** flags on cookies.
- In CodeIgniter set `$forceGlobalSecureRequests = true` in `Config\App`, and use an `https://` base URL.
- **Automate certificate renewal** (for example certbot) and monitor expiry. Install the full certificate chain.
- **Test** the configuration with a tool such as Qualys SSL Labs.

### Question 3.c [8 Marks]

Discuss the motivation of implementing a framework for PHP development.

### Answer 3.c

Plain PHP does not enforce any structure. Without one, projects often become mixed HTML and SQL ("spaghetti code") that is hard to maintain and insecure. A framework addresses these problems.

- **Productivity and speed.** Common features (routing, database access, validation, sessions, file upload, templating, email) are ready to use, so developers concentrate on the business problem and deliver sooner.
- **Structure and consistency.** The framework enforces MVC and conventions, so code is organised in the same way across projects and teams. New developers become productive quickly.
- **Maintainability and reuse.** Separation of concerns, and reusable libraries and helpers, make the application easier to change and extend. Less code means fewer bugs.
- **Security.** Frameworks include protection against common attacks (SQL injection through bound queries, XSS through output escaping, CSRF tokens, secure session handling, input filtering). These are tested by a large community and updated when flaws are found.
- **Testing.** Structured code is easier to unit test and automated testing tools are often included.
- **Community and support.** Documentation, tutorials, plugins and regular updates. A larger pool of developers who already know the framework.
- **Portability and standards.** Support for databases and hosting environments, and for modern practices such as namespaces and Composer.
- **Cost.** Lower development and maintenance cost over the life of the application.

Trade-offs: a learning curve, some overhead and dependence on the framework's conventions and release cycle.

## Question 4 - PHP Associative Arrays [33 Marks]

The following table represents the monthly rainfall in millimetres at Shannon Airport Weather Station.

| | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|
| JAN | 92.9 | 147.1 | 175.9 | 130.6 | 107.7 |
| FEB | 53.7 | 154.9 | 195.1 | 91.1 | 144.6 |
| MAR | 92.8 | 72.3 | 87.2 | 106.8 | 64.4 |
| APR | 64.2 | 55.4 | 38.3 | 63.6 | 42.0 |
| MAY | 135.3 | 128.6 | 90.4 | 111.2 | 45.4 |
| JUNE | 37.1 | 63.4 | 40.5 | 27.2 | 68.0 |
| JULY | 76.5 | 31.6 | 35.8 | 82.7 | 66.9 |
| AUG | 97.1 | 153.8 | 90.0 | 93.4 | 107.4 |
| SEP | 39.2 | 16.1 | 72.4 | 87.9 | 88.5 |
| OCT | 57.6 | 125.2 | 105.2 | 49.7 | 35.3 |
| NOV | 184.4 | 154.4 | 129.3 | 190.5 | 69.2 |
| DEC | 274.3 | 100.7 | 110.2 | 233.2 | 74.0 |

The code in the answers generates random values (20 to 300) as Question 4.a asks, so its output differs on each run. The worked results are calculated from the table printed in the paper.

### Question 4.a [8 Marks]

Write the code to represent the table above. Associated with each month is a set of rain fall measurements for each of the last five years. These figures should be randomly assigned values in the range 20-300.

### Answer 4.a

An associative array: month name maps to an associative array of year to rainfall in millimetres. Values are random decimals with one decimal place.

```php
<?php

declare(strict_types=1);

$months = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUNE', 'JULY', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
$years  = [2015, 2016, 2017, 2018, 2019];

$rainfall = [];

foreach ($months as $month) {
    foreach ($years as $year) {
        // random value from 20.0 to 300.0, one decimal place
        $rainfall[$month][$year] = mt_rand(200, 3000) / 10;
    }
}
```

### Question 4.b [6 Marks]

Calculate the average, minimum and maximum rainfall that was registered in the five-year period for each month.

### Answer 4.b

```php
$monthStats = [];

foreach ($rainfall as $month => $values) {
    $monthStats[$month] = [
        'average' => array_sum($values) / count($values),
        'min'     => min($values),
        'max'     => max($values),
    ];
}
```

For the table in the paper:

| Month | Average | Min | Max |
|---|---|---|---|
| JAN | 130.84 | 92.9 | 175.9 |
| FEB | 127.88 | 53.7 | 195.1 |
| MAR | 84.70 | 64.4 | 106.8 |
| APR | 52.70 | 38.3 | 64.2 |
| MAY | 102.18 | 45.4 | 135.3 |
| JUNE | 47.24 | 27.2 | 68.0 |
| JULY | 58.70 | 31.6 | 82.7 |
| AUG | 108.34 | 90.0 | 153.8 |
| SEP | 60.82 | 16.1 | 88.5 |
| OCT | 74.60 | 35.3 | 125.2 |
| NOV | 145.56 | 69.2 | 190.5 |
| DEC | 158.48 | 74.0 | 274.3 |

### Question 4.c [6 Marks]

For each of the five years, calculate the average, minimum and maximum rainfall that was registered in Shannon.

### Answer 4.c

```php
$yearStats = [];

foreach ($years as $year) {
    $yearValues = array_column($rainfall, $year);   // all 12 months for this year

    $yearStats[$year] = [
        'average' => array_sum($yearValues) / count($yearValues),
        'min'     => min($yearValues),
        'max'     => max($yearValues),
    ];
}
```

For the table in the paper:

| Year | Average | Min | Max |
|---|---|---|---|
| 2015 | 100.43 | 37.1 | 274.3 |
| 2016 | 100.29 | 16.1 | 154.9 |
| 2017 | 97.52 | 35.8 | 195.1 |
| 2018 | 105.66 | 27.2 | 233.2 |
| 2019 | 76.12 | 35.3 | 144.6 |

### Question 4.d [7 Marks]

Display the contents of the array in table format as neatly as possible. For each rainfall measurement, print the values that are greater than the monthly average in orange. Also display the monthly and yearly averages, minimums and maximums.

### Answer 4.d

The monthly statistics are added as three final columns and the yearly statistics as three final rows. A value greater than the monthly average is printed in orange.

```php
echo '<table border="1" cellpadding="6" style="border-collapse:collapse; text-align:right;">';
echo '<tr><th>Month</th>';

foreach ($years as $year) {
    echo '<th>' . $year . '</th>';
}

echo '<th>Average</th><th>Min</th><th>Max</th></tr>';

foreach ($rainfall as $month => $values) {
    echo '<tr><th>' . $month . '</th>';

    foreach ($years as $year) {
        $value = $values[$year];
        $style = ($value > $monthStats[$month]['average']) ? ' style="color:orange; font-weight:bold;"' : '';
        echo '<td' . $style . '>' . number_format($value, 1) . '</td>';
    }

    echo '<td>' . number_format($monthStats[$month]['average'], 2) . '</td>';
    echo '<td>' . number_format($monthStats[$month]['min'], 1) . '</td>';
    echo '<td>' . number_format($monthStats[$month]['max'], 1) . '</td></tr>';
}

foreach (['average' => 'Average', 'min' => 'Min', 'max' => 'Max'] as $key => $label) {
    echo '<tr><th>' . $label . '</th>';

    foreach ($years as $year) {
        echo '<td>' . number_format($yearStats[$year][$key], $key === 'average' ? 2 : 1) . '</td>';
    }

    echo '<td colspan="3"></td></tr>';
}

echo '</table>';
```

For the table in the paper (bold stands in for orange):

| | 2015 | 2016 | 2017 | 2018 | 2019 | Average | Min | Max |
|---|---|---|---|---|---|---|---|---|
| JAN | 92.9 | **147.1** | **175.9** | 130.6 | 107.7 | 130.84 | 92.9 | 175.9 |
| FEB | 53.7 | **154.9** | **195.1** | 91.1 | **144.6** | 127.88 | 53.7 | 195.1 |
| MAR | **92.8** | 72.3 | **87.2** | **106.8** | 64.4 | 84.70 | 64.4 | 106.8 |
| APR | **64.2** | **55.4** | 38.3 | **63.6** | 42.0 | 52.70 | 38.3 | 64.2 |
| MAY | **135.3** | **128.6** | 90.4 | **111.2** | 45.4 | 102.18 | 45.4 | 135.3 |
| JUNE | 37.1 | **63.4** | 40.5 | 27.2 | **68.0** | 47.24 | 27.2 | 68.0 |
| JULY | **76.5** | 31.6 | 35.8 | **82.7** | **66.9** | 58.70 | 31.6 | 82.7 |
| AUG | 97.1 | **153.8** | 90.0 | 93.4 | 107.4 | 108.34 | 90.0 | 153.8 |
| SEP | 39.2 | 16.1 | **72.4** | **87.9** | **88.5** | 60.82 | 16.1 | 88.5 |
| OCT | 57.6 | **125.2** | **105.2** | 49.7 | 35.3 | 74.60 | 35.3 | 125.2 |
| NOV | **184.4** | **154.4** | 129.3 | **190.5** | 69.2 | 145.56 | 69.2 | 190.5 |
| DEC | **274.3** | 100.7 | 110.2 | **233.2** | 74.0 | 158.48 | 74.0 | 274.3 |
| **Average** | 100.43 | 100.29 | 97.52 | 105.66 | 76.12 | | | |
| **Min** | 37.1 | 16.1 | 35.8 | 27.2 | 35.3 | | | |
| **Max** | 274.3 | 154.9 | 195.1 | 233.2 | 144.6 | | | |

### Question 4.e [6 Marks]

Determine and display which month of which year had the greatest rainfall and show what the corresponding value was.

### Answer 4.e

```php
$greatest      = 0.0;
$greatestMonth = '';
$greatestYear  = 0;

foreach ($rainfall as $month => $values) {
    foreach ($values as $year => $value) {
        if ($value > $greatest) {
            $greatest      = $value;
            $greatestMonth = $month;
            $greatestYear  = $year;
        }
    }
}

echo 'Greatest rainfall: ' . $greatestMonth . ' ' . $greatestYear
    . ' with ' . number_format($greatest, 1) . ' mm';
```

For the table in the paper: **DEC 2015, with 274.3 mm.**
