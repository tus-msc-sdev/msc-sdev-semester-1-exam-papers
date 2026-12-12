# SODV07053 Secure Web Development: Winter Examinations 2024/2025: Solution

[Questions only](2024-2025-secure-web-development-sodv07053-paper.md)

> [!NOTE]
> Study answers written for revision, not official solutions from the examiners.

**Time Allowed:** 2 Hours

**Instructions:** Answer 3 questions. All questions carry equal marks. Total marks available on paper is 99. Marks will be scaled to 100 on correction.

## Question 1 [33 Marks]
### Question 1.a [6 Marks]

The Hypertext Transfer Protocol (HTTP) is designed to enable communications between clients and servers. HTTP works as a request-response protocol between a client and server.

Contrast the two most commonly used HTTP methods.

### Answer 1.a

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

### Question 1.b [16 Marks]

Identify two MVC frameworks available to a PHP developer. (2 marks)

Select one of these frameworks and describe how the MVC components are implemented in the framework. (9 marks)

Include a diagram in your answer. (5 marks)

### Answer 1.b

**Two PHP MVC frameworks (2 marks)**

- CodeIgniter 4
- Laravel

(Symfony, CakePHP and Yii are also acceptable.)

**CodeIgniter 4: how MVC is implemented (9 marks)**

- **Model.** A class in `app/Models` that extends `CodeIgniter\Model`. It represents a database table and handles all data access: `find()`, `findAll()`, `insert()`, `update()`, `delete()`, plus the Query Builder. It defines `$table`, `$primaryKey`, `$allowedFields` (protects against mass assignment) and validation rules. It contains no HTML and does not handle requests.
- **View.** A PHP template file in `app/Views`. It is loaded with `view('name', $data)`. The data array is extracted into variables. The View contains presentation only. Output is escaped with `esc()` to prevent XSS. Layouts and view cells allow reuse.
- **Controller.** A class in `app/Controllers` that extends `BaseController`. It receives the request, validates input, calls the Model and passes the result to the View. It is the co-ordinator and has no SQL and no HTML.
- **Router.** `app/Config/Routes.php` maps a URI and HTTP verb to a Controller method.
- **Filters.** Run before or after a Controller (for example CSRF and authentication).
- **Request and flow.** `public/index.php` is the single entry point (front controller). The framework boots, the Router finds the route, Filters run, the Controller executes, the Model is called, and the View is rendered and returned as the Response.

```php
// app/Models/ProductModel.php
namespace App\Models;

use CodeIgniter\Model;

class ProductModel extends Model
{
    protected $table         = 'products';
    protected $primaryKey    = 'id';
    protected $allowedFields = ['name', 'price'];
}

// app/Controllers/Products.php
namespace App\Controllers;

use App\Models\ProductModel;

class Products extends BaseController
{
    public function show(int $id)
    {
        $product = (new ProductModel())->find($id);

        return view('products/show', ['product' => $product]);
    }
}

// app/Views/products/show.php
// <h1><?= esc($product['name']) ?></h1>
```

**Diagram (5 marks)**

```text
                +-----------------------------+
   Browser ---> | public/index.php            |
   (Request)    | (front controller)          |
                +--------------+--------------+
                               |
                               v
                +-----------------------------+
                | Router (Routes.php)         |
                +--------------+--------------+
                               |
                               v
                +-----------------------------+
                | Filters (CSRF, auth)        |
                +--------------+--------------+
                               |
                               v
                +-----------------------------+
                | CONTROLLER                  |
                | validate input, co-ordinate |
                +------+--------------+-------+
                       |              ^
          1. ask for   |              | 2. data returned
             data      v              |
                +--------------+      |
                | MODEL        |------+
                | data access  |<----> Database
                +--------------+
                       |
                       | 3. controller passes data to view
                       v
                +-----------------------------+
                | VIEW                        |
                | HTML template, esc() output |
                +--------------+--------------+
                               |
                               v
   Browser <------------ Response (HTML)
```

### Question 1.c [5 Marks]

Examine how URI routing is implemented in CodeIgniter 4 (CI4). Use examples to support your answer.

### Answer 1.c

- Routing maps a URI and HTTP verb to a Controller method. Routes are defined in `app/Config/Routes.php`.
- CI4 has **auto-routing disabled by default**. Defining routes explicitly is recommended and more secure, because only the methods you expose are reachable.
- Routes can be limited to a verb: `get()`, `post()`, `put()`, `delete()`, or `match()` for several.
- **Placeholders** capture URI segments and pass them to the method as arguments: `(:num)`, `(:alpha)`, `(:alphanum)`, `(:segment)`, `(:any)`.
- **Route groups** share a prefix and filters. **Named routes** and `route_to()` avoid hard-coded URLs. `resource()` creates a set of RESTful routes.

```php
// Static route
$routes->get('/', 'Home::index');

// Placeholder: /products/12 passes 12 to show($id)
$routes->get('products/(:num)', 'Products::show/$1');

// POST route
$routes->post('wishlist/add', 'Wishlist::add');

// Group with a filter
$routes->group('admin', ['filter' => 'auth'], static function ($routes) {
    $routes->get('dashboard', 'Admin\Dashboard::index');
});

// Named route
$routes->get('login', 'Auth::login', ['as' => 'login']);

// RESTful resource
$routes->resource('orders');
```

### Question 1.d [6 Marks]

Discuss the use of passwords as a security measure in a web application.

### Answer 1.d

- Passwords are the most common form of **authentication**: something the user knows. They prove identity so the application can decide what the user may access.
- **Weaknesses:** users choose weak or reused passwords, passwords can be guessed, phished, shared or stolen, and brute-force and credential-stuffing attacks are common.
- **Storage.** Never store plain text. Store a salted hash made with a slow, purpose-built algorithm (bcrypt or Argon2). In PHP use `password_hash()` and `password_verify()`. Fast hashes such as MD5 or SHA-1 are not suitable.
- **Policy.** Enforce a minimum length (long passphrases are better than complex short ones), check against lists of known breached passwords, and do not force frequent arbitrary changes.
- **Protection of the login.** Use HTTPS, rate limiting or account lockout, generic error messages ("invalid email or password"), and log failed attempts.
- **Reset.** Use a time-limited, single-use token sent to the registered email. Never email the password.
- **Multi-factor authentication** adds a second factor (app code, hardware key) and greatly reduces the risk if a password is stolen.
- Passwords are one layer. They must be combined with secure sessions, authorisation and monitoring.

```php
$hash = password_hash($plainPassword, PASSWORD_DEFAULT);

if (password_verify($plainPassword, $hash)) {
    // password is correct
}
```

## Question 2 [33 Marks]
### Question 2.a [17 Marks]

Using the use case "Customer Adds Item to Wishlist" as an example, discuss how the flow of control passes between the different components - Model (3 marks), View (3 marks) and Controller (3 marks) of a CodeIgniter 4 (CI4) compliant application.

Supplement your answer with a diagram (4 marks) and make reference to the validation and sanitizing of input as well as error handling. (4 marks)

### Answer 2.a

**Flow of control**

1. The customer clicks "Add to Wishlist" on a product page (View). The browser sends `POST /wishlist/add` with the product id and the CSRF token.
2. The Router maps `wishlist/add` to `Wishlist::add`. The `auth` and CSRF Filters run first.
3. The Controller validates the input.
4. The Controller calls the Models to check the product exists and to save the wishlist entry.
5. The Controller redirects (Post/Redirect/Get) to `/wishlist`, which loads the wishlist View with the data.
6. The View displays the wishlist, or an error or success message.

**Model (3 marks)**

- `ProductModel` confirms the product exists. `WishlistModel` stores the row (`user_id`, `product_id`, `created_at`).
- The Model owns the data rules: `$allowedFields`, a unique key on (`user_id`, `product_id`) to stop duplicates, and parameterised queries through the Query Builder.
- It returns data or a result to the Controller. It never produces HTML.

**View (3 marks)**

- Shows the "Add to Wishlist" form (with `csrf_field()`) and later the wishlist page.
- Displays flash messages and validation errors.
- Escapes all output with `esc()`. It holds no business logic and does not call the Model.

**Controller (3 marks)**

- Receives the request, validates and sanitises the input, calls the Models, and chooses the response (redirect, View or error).
- It is the only component that talks to both the Model and the View.

**Diagram (4 marks)**

```text
 Customer (browser)
      |  1. POST /wishlist/add  (product_id + CSRF token)
      v
 +-----------+     +-----------------+
 |  Router   |---->| Filters         |
 +-----------+     | (CSRF, auth)    |
                   +--------+--------+
                            |
                            v
                   +-----------------+   2. validate input
                   |   CONTROLLER    |-----------------------+
                   |   Wishlist::add |                       |
                   +----+-------+----+                  invalid?
                        |       ^                            |
        3. find/insert  |       | 4. result                  |
                        v       |                            |
                   +-----------------+                       |
                   |  MODELS         |                       |
                   |  ProductModel   |                       |
                   |  WishlistModel  |<--> Database          |
                   +-----------------+                       |
                        |                                    |
                        | 5. success: redirect               | error: back to
                        v                                    v the form with errors
                   +--------------------------------------------+
                   | VIEW  (wishlist page / product page)       |
                   | shows items or messages, output with esc() |
                   +----------------------+---------------------+
                                          |
                                          v
                                  Response to browser
```

**Validation, sanitising and error handling (4 marks)**

- **Validate** on the server with the CI4 validation library. Check type, range and existence. Client-side checks are only a convenience.
- **Sanitise / escape.** Cast ids to integers, use the Query Builder (bound parameters, no SQL injection) and escape output with `esc()` (no XSS). Trim and filter free text input.
- **Errors.** On validation failure, redirect back with `withInput()` and the error messages. For unexpected errors, log the detail (`log_message()`) and show a generic message. Production mode must not display stack traces or SQL errors. Use `PageNotFoundException` for a missing product.

```php
public function add()
{
    $rules = [
        'product_id' => 'required|is_natural_no_zero',
    ];

    if (! $this->validate($rules)) {
        return redirect()->back()->withInput()
            ->with('errors', $this->validator->getErrors());
    }

    $productId = (int) $this->request->getPost('product_id');

    if ((new \App\Models\ProductModel())->find($productId) === null) {
        throw \CodeIgniter\Exceptions\PageNotFoundException::forPageNotFound();
    }

    try {
        (new \App\Models\WishlistModel())->insert([
            'user_id'    => session()->get('user_id'),
            'product_id' => $productId,
        ]);
    } catch (\Throwable $e) {
        log_message('error', $e->getMessage());

        return redirect()->back()->with('errors', ['Sorry, the item could not be added.']);
    }

    return redirect()->to('/wishlist')->with('message', 'Item added to your wishlist.');
}
```

### Question 2.b [16 Marks]

HTTP is a stateless protocol which means that the protocol has no built-in way of maintaining state between two transactions. Cookies are a way of maintaining any such state.

In your answer-book, explain browser cookies and how they work in CodeIgniter 4 (CI4) as well as outlining some code fragments which demonstrate how data can be passed between scripts. (11 marks)

Include in your answer, a discussion on how cookies can be used in Remember Me functionality during login. (5 marks)

### Answer 2.b

**Browser cookies and how they work in CI4 (11 marks)**

- A cookie is a small piece of data (name, value and attributes) that the server asks the browser to store. The server sends it in a `Set-Cookie` response header. The browser then returns it in the `Cookie` request header on every later request to the same site. This is how a stateless protocol gets state, for example a session id.
- Attributes: `Expires` / `Max-Age` (lifetime; without it the cookie lasts until the browser closes), `Domain`, `Path`, `Secure` (HTTPS only), `HttpOnly` (not readable by JavaScript, reduces XSS impact) and `SameSite` (reduces CSRF).
- Limits: about 4 KB each, and the user can read, change or delete them. **Never trust cookie contents** and never store passwords or sensitive data in them.
- In CI4, cookie defaults (prefix, domain, path, secure, httponly, samesite) are in `app/Config/Cookie.php`. Cookies are set on the Response and read from the Request. The `cookie` helper provides `set_cookie()`, `get_cookie()` and `delete_cookie()`. Sessions use a cookie that holds only the session id; the data stays on the server.

```php
// Set a cookie (script 1: controller)
helper('cookie');

set_cookie([
    'name'     => 'theme',
    'value'    => 'dark',
    'expire'   => 86400 * 30,   // 30 days, in seconds
    'secure'   => true,
    'httponly' => true,
    'samesite' => 'Lax',
]);

// Or using the response object
$this->response->setCookie('theme', 'dark', 86400 * 30);

// Read it (script 2: another controller or request)
$theme = get_cookie('theme');                  // helper
$theme = $this->request->getCookie('theme');   // request object

// Delete it
delete_cookie('theme');
$this->response->deleteCookie('theme');

// Session data uses a cookie holding only the session id
session()->set('user_id', 42);
$id = session()->get('user_id');
```

- **Passing data between scripts:** the first request sets the cookie, the browser stores it, and a later request (a different Controller or page) reads it with `get_cookie()`. Because the value comes from the browser, it is validated before use.

**Remember Me (5 marks)**

- A normal login session ends when the browser closes or the session times out. "Remember Me" keeps the user signed in using a long-lived **persistent cookie** (for example 30 days).
- **Do not** store the user id or password in the cookie. A safe approach is the selector and validator token pattern:
  1. At login, with "Remember Me" ticked, generate a random **selector** and a random **validator** (`random_bytes()`).
  2. Store in the database: user id, selector, a **hash** of the validator, and an expiry date.
  3. Send a cookie containing `selector:validator` with `HttpOnly`, `Secure` and `SameSite` set.
  4. On a later visit with no session, read the cookie, look up the selector, hash the supplied validator and compare using `hash_equals()`. If it matches and has not expired, log the user in and **regenerate the session id**.
  5. **Rotate** the token on each use. Delete the token and the cookie on logout and when the password changes.
- Risks: cookie theft (mitigated by HttpOnly, HTTPS and token hashing in the database) and long exposure. Require the password again for sensitive actions such as changing the password or making a payment.

```php
helper('cookie');

// At login, if "Remember Me" was ticked
$selector  = bin2hex(random_bytes(9));
$validator = bin2hex(random_bytes(32));

(new \App\Models\RememberTokenModel())->insert([
    'user_id'  => $userId,
    'selector' => $selector,
    'token'    => hash('sha256', $validator),
    'expires'  => date('Y-m-d H:i:s', time() + 86400 * 30),
]);

set_cookie([
    'name'     => 'remember',
    'value'    => $selector . ':' . $validator,
    'expire'   => 86400 * 30,
    'secure'   => true,
    'httponly' => true,
    'samesite' => 'Lax',
]);
```

## Question 3 [33 Marks]
### Question 3.a [6 Marks]

The Open Worldwide Application Security Project (OWASP) is a nonprofit foundation that works to improve the security of software.

Discuss the role that OWASP plays and its purpose in web application security.

### Answer 3.a

- OWASP is an open, community-driven, non-profit foundation. Its purpose is to make software security visible so that people and organisations can make informed decisions. Its materials are free and vendor neutral.
- **OWASP Top 10.** A regularly updated awareness document that lists the most critical web application security risks (for example Broken Access Control, Cryptographic Failures, Injection). It is widely used as a baseline by developers, auditors and in compliance standards.
- **Standards and guides.** Application Security Verification Standard (ASVS), Cheat Sheet Series, Web Security Testing Guide (WSTG), and the Software Assurance Maturity Model (SAMM).
- **Tools.** ZAP (Zed Attack Proxy) for security testing, Dependency-Check for vulnerable libraries, and deliberately vulnerable training applications such as Juice Shop.
- **Community.** Local chapters, conferences and training that raise security awareness and promote secure development practice from the design stage onwards.
- **Overall role:** to educate, set common terminology and priorities, and give practical, free tools and guidance to reduce vulnerabilities.

### Question 3.b [18 Marks]

Due to an ever-increasing reliance on the web as a means of doing business and delivering service, websites are often attacked by hackers. As a result, industry is paying increased attention to the security of the web applications. OWASP has identified Broken Access Control as a critical security vulnerability.

i. What is Broken Access Control and why is it considered a security risk in web applications? (6 marks)

ii. Construct 2 example attack scenarios to support your answer. (6 marks)

iii. Describe prevention techniques that may be used to guard against this threat. (6 marks)

### Answer 3.b

**i. What it is and why it is a risk (6 marks)**

- Access control enforces policy so that users cannot act outside their intended permissions. **Broken Access Control** is when these restrictions are missing, incomplete or can be bypassed.
- Typical forms: viewing or changing another user's data by altering an id (Insecure Direct Object Reference), accessing admin pages without being an admin, privilege escalation (acting as an admin or acting as a user without logging in), changing a role in a hidden field or token, missing checks on API methods, and forced browsing to unlinked URLs.
- **Why it is a risk:** it leads directly to unauthorised disclosure, modification or deletion of data and to misuse of functions. It can cause data breaches (GDPR penalties), fraud and loss of trust. It is simple to exploit (often only a changed URL) and it was ranked the number one risk in the OWASP Top 10 (2021). Authentication does not fix it, because the user is genuinely logged in but is allowed to do too much.

**ii. Two attack scenarios (6 marks)**

*Scenario 1: Insecure Direct Object Reference.* A customer views their invoice at `/invoices/1001`. The application only checks that the user is logged in. The attacker changes the URL to `/invoices/1002`, `/invoices/1003` and so on, and reads other customers' names, addresses and purchases. A simple script can enumerate every invoice in minutes.

*Scenario 2: Forced browsing and privilege escalation.* The "Admin" link is hidden from normal users, but the page `/admin/users` has no server-side check. A normal user types the URL and can list, edit or delete accounts. In a variation, the user edits the hidden field `role=user` to `role=admin` in a profile form and the server trusts it.

**iii. Prevention techniques (6 marks)**

- **Deny by default.** Every resource is forbidden unless explicitly permitted.
- **Enforce on the server** for every request. Hiding a link or disabling a button is not access control.
- **Check ownership** of each record, in the query or Model, and not only that the user is logged in.
- Use **role-based access control** implemented once and reused. In CI4 use **Filters** on routes and groups.
- Never take the role, user id or price from the client. Take them from the server-side session.
- Use **unpredictable identifiers** (UUIDs) as a secondary measure.
- Disable directory listing, protect uploaded files and keep sensitive files outside the web root.
- **Rate limit** API and enumeration attempts. **Log** access control failures and alert on repeats.
- Invalidate sessions and tokens at logout. **Test** authorisation rules automatically and in security testing.

```php
// Ownership check in the controller
$invoice = $invoiceModel
    ->where('id', $id)
    ->where('user_id', session()->get('user_id'))
    ->first();

if ($invoice === null) {
    throw \CodeIgniter\Exceptions\PageNotFoundException::forPageNotFound();
}

// Role check with a route filter
$routes->group('admin', ['filter' => 'role:admin'], static function ($routes) {
    $routes->get('users', 'Admin\Users::index');
});
```

### Question 3.c [9 Marks]

Outline your understanding of the following security principles:

i. Compartmentalisation (3 marks)

ii. Never trust user input (3 marks)

iii. Fail securely (3 marks)

### Answer 3.c

**i. Compartmentalisation (3 marks)**

- Divide a system into separate parts (compartments) with controlled boundaries, so a breach in one part does not give access to the rest. It limits the "blast radius".
- It is linked to **least privilege** and **defence in depth**.
- Examples: separate database accounts per application, a web server that cannot reach the internal network, separate admin and public areas, containers and virtual machines, storing uploads outside the web root, and network segmentation.

**ii. Never trust user input (3 marks)**

- All data that comes from outside the application (form fields, URL parameters, cookies, headers, file uploads, API requests) can be forged or malicious, including data that passed client-side checks.
- The application must **validate** on the server (allow-list of type, length, format and range), **sanitise** where needed, and **escape or encode** at the point of use (parameterised queries for SQL, `esc()` for HTML).
- This prevents SQL injection, XSS, command injection and path traversal.

**iii. Fail securely (3 marks)**

- When an error or failure occurs, the system should fall into a secure state and not an open one.
- Examples: if the authorisation check fails or throws an exception, **deny** access. If the authentication service is unavailable, do not let users in. Roll back incomplete transactions.
- Error messages must be generic for users. Detailed errors and stack traces go to the logs only, and debug mode is off in production.
- Do not leave sensitive data or temporary files behind after a failure.

## Question 4 [33 Marks]

The following table represents the monthly rainfall in millimetres at Shannon Airport Weather Station for the first 6 months of each year.

| | 2019 | 2020 | 2021 | 2022 | 2023 |
|---|---|---|---|---|---|
| JAN | 92.9 | 147.1 | 175.9 | 130.6 | 107.7 |
| FEB | 53.7 | 154.9 | 195.1 | 91.1 | 144.6 |
| MAR | 92.8 | 72.3 | 87.2 | 106.8 | 64.4 |
| APR | 64.2 | 55.4 | 38.3 | 63.6 | 42.0 |
| MAY | 135.3 | 128.6 | 90.4 | 111.2 | 45.4 |
| JUNE | 37.1 | 63.4 | 40.5 | 27.2 | 68.0 |

The table in the paper gives the rainfall values for 2019 to 2023. The code below follows Question 4.a and generates its own random values in the range 30 - 150, so its output differs on each run. The worked results at the end are calculated from the table printed in the paper.

### Question 4.a [8 Marks]

Write the code to represent the table above. Associated with each month is a set of rain fall measurements for each of the last five years. These figures should be randomly assigned values in the range 30 - 150.

### Answer 4.a

An associative array: month name maps to an associative array of year to rainfall in millimetres. Values are random decimals with one decimal place.

```php
<?php

declare(strict_types=1);

$months = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUNE'];
$years  = [2019, 2020, 2021, 2022, 2023];

$rainfall = [];

foreach ($months as $month) {
    foreach ($years as $year) {
        // random value from 30.0 to 150.0, one decimal place
        $rainfall[$month][$year] = mt_rand(300, 1500) / 10;
    }
}
```

### Question 4.b [5 Marks]

Calculate the average rainfall that was registered for each month.

### Answer 4.b

```php
$monthlyAverage = [];

foreach ($rainfall as $month => $values) {
    $monthlyAverage[$month] = array_sum($values) / count($values);
}
```

### Question 4.c [5 Marks]

For each of the five years, calculate maximum rainfall that was registered.

### Answer 4.c

```php
$yearlyMax = [];

foreach ($years as $year) {
    $yearValues = array_column($rainfall, $year);   // all months for this year
    $yearlyMax[$year] = max($yearValues);
}
```

### Question 4.d [9 Marks]

Display the contents of the array in table format as neatly as possible. For each rainfall measurement, print the values that are greater than the monthly average in orange. Also display the monthly averages and the yearly maximums.

### Answer 4.d

A value greater than the monthly average is printed in orange. The average is added as a final column and the yearly maximums as a final row.

```php
echo '<table border="1" cellpadding="6" style="border-collapse:collapse; text-align:right;">';
echo '<tr><th>Month</th>';

foreach ($years as $year) {
    echo '<th>' . $year . '</th>';
}

echo '<th>Average</th></tr>';

foreach ($rainfall as $month => $values) {
    echo '<tr><th>' . $month . '</th>';

    foreach ($years as $year) {
        $value = $values[$year];
        $style = ($value > $monthlyAverage[$month]) ? ' style="color:orange; font-weight:bold;"' : '';
        echo '<td' . $style . '>' . number_format($value, 1) . '</td>';
    }

    echo '<td>' . number_format($monthlyAverage[$month], 2) . '</td></tr>';
}

echo '<tr><th>Max</th>';

foreach ($years as $year) {
    echo '<td>' . number_format($yearlyMax[$year], 1) . '</td>';
}

echo '<td></td></tr>';
echo '</table>';
```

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

## Worked results for the table printed in the paper

Values greater than the monthly average are shown in bold. The page below is plain Markdown, so bold stands in for orange.

| | 2019 | 2020 | 2021 | 2022 | 2023 | Average |
|---|---|---|---|---|---|---|
| JAN | 92.9 | **147.1** | **175.9** | 130.6 | 107.7 | 130.84 |
| FEB | 53.7 | **154.9** | **195.1** | 91.1 | **144.6** | 127.88 |
| MAR | **92.8** | 72.3 | **87.2** | **106.8** | 64.4 | 84.70 |
| APR | **64.2** | **55.4** | 38.3 | **63.6** | 42.0 | 52.70 |
| MAY | **135.3** | **128.6** | 90.4 | **111.2** | 45.4 | 102.18 |
| JUNE | 37.1 | **63.4** | 40.5 | 27.2 | **68.0** | 47.24 |
| **Max** | 135.3 | 154.9 | 195.1 | 130.6 | 144.6 | |

**Question 4.b - monthly averages (millimetres)**

| Month | Average |
|---|---|
| JAN | 130.84 |
| FEB | 127.88 |
| MAR | 84.70 |
| APR | 52.70 |
| MAY | 102.18 |
| JUNE | 47.24 |

**Question 4.c - yearly maximums (millimetres)**

| Year | Maximum | Month |
|---|---|---|
| 2019 | 135.3 | MAY |
| 2020 | 154.9 | FEB |
| 2021 | 195.1 | FEB |
| 2022 | 130.6 | JAN |
| 2023 | 144.6 | FEB |

**Question 4.e - greatest rainfall:** FEB 2021, with 195.1 mm.
