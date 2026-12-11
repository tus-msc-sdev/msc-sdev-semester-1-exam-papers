# SODV07053 - Secure Web Development
## Winter Examinations 2025/2026 - Model Solution

Answer 3 questions only. Model answers for all four are given below. Mark allocations follow the paper.

---

## QUESTION 1

### Q 1(a) - Image upload and manipulation in CodeIgniter 4 (15 marks)

**Project reference:** a user profile / product gallery feature where a user uploads an image, a thumbnail is generated, and the image is displayed on a listing page.

**Process (10 marks)**

- The View contains a form built with `form_open_multipart()`. This sets `enctype="multipart/form-data"` so the file is sent in the request body.
- The browser sends a POST request. CodeIgniter routes it to a Controller method.
- The Controller retrieves the file with `$this->request->getFile('image')`. This returns an `UploadedFile` object.
- The Controller validates the upload before touching it. Rules check that a file was uploaded, that it is an image, the MIME type and the maximum size.
- The file is given a random name with `getRandomName()`. This stops filename collisions and prevents user-controlled filenames reaching the file system.
- The file is moved from the temporary PHP upload directory to permanent storage with `move()`.
- The image is manipulated with the Image Manipulation class (`\Config\Services::image()`). Typical operations are `resize()`, `fit()`, `crop()`, `rotate()` and `text()` (watermark). The result is saved with `save()`.
- The Model saves the file reference to the database.

```php
<?php

namespace App\Controllers;

use App\Models\ImageModel;

class Gallery extends BaseController
{
    public function upload()
    {
        $rules = [
            'image' => [
                'label' => 'Image',
                'rules' => 'uploaded[image]'
                    . '|is_image[image]'
                    . '|mime_in[image,image/jpg,image/jpeg,image/png]'
                    . '|max_size[image,2048]',
            ],
        ];

        if (! $this->validate($rules)) {
            return view('gallery/upload', ['errors' => $this->validator->getErrors()]);
        }

        $file    = $this->request->getFile('image');
        $newName = $file->getRandomName();

        // Store outside the public web root
        $file->move(WRITEPATH . 'uploads', $newName);

        // Create a thumbnail
        \Config\Services::image()
            ->withFile(WRITEPATH . 'uploads/' . $newName)
            ->fit(150, 150, 'center')
            ->save(WRITEPATH . 'uploads/thumbs/' . $newName);

        // Save the reference, not the image
        $model = new ImageModel();
        $model->insert([
            'user_id'   => session()->get('user_id'),
            'file_name' => $newName,
            'mime_type' => $file->getClientMimeType(),
            'size'      => $file->getSize(),
        ]);

        return redirect()->to('/gallery');
    }
}
```

**File storage**

- The image file is stored on the file system, not in the database.
- Storing in `WRITEPATH` (outside `public/`) means files cannot be requested directly or executed. They are served through a Controller method after an access check.
- Original and thumbnail are kept in separate folders.

**Database impact**

- Only metadata is stored: id, owner, file name, MIME type, size and timestamp.
- This keeps the database small and fast, and keeps backups manageable.
- Deleting a record must also delete the file on disk, otherwise orphan files build up.

**Roles of Model, View and Controller (5 marks)**

- **Model** (`ImageModel`): handles data access. Inserts, retrieves and deletes the image records. Defines `$allowedFields` to protect against mass assignment. Contains no request handling or HTML.
- **View** (`gallery/upload`, `gallery/index`): presents the upload form and shows the thumbnails and any validation errors. Contains presentation only. Output is escaped with `esc()`.
- **Controller** (`Gallery`): receives the request, validates the file, moves and manipulates it, calls the Model, then selects the View or redirects. It co-ordinates the other two components.

---

### Q 1(b) - Contrasting HTTP methods (6 marks)

The two most common methods are **GET** and **POST**.

| Feature | GET | POST |
|---|---|---|
| Purpose | Retrieve a resource | Send data to the server to create or process |
| Data location | In the URL query string | In the request body |
| Visibility | Visible in the address bar, history, logs and Referer header | Not visible in the URL |
| Length | Limited by URL length (browser and server dependent) | No practical limit set by the method |
| Data type | Text only (URL encoded) | Text and binary (for example file uploads) |
| Idempotent and safe | Yes. Repeating it should not change server state | No. Repeating it may create duplicate records |
| Caching and bookmarking | Can be cached and bookmarked | Not cached by default and not bookmarkable |
| Security | Unsuitable for passwords or sensitive data | Better suited to sensitive data, but still needs HTTPS and CSRF protection |

**Project use:** GET was used to list and view products (`/products/12`). POST was used for login, registration, add to cart and file upload.

---

### Q 1(c) - Terms (12 marks)

**1. Denial of Service (4 marks)**

- An attack that aims to make a system or website unavailable to legitimate users.
- It works by overwhelming the server, network or application with traffic or requests, or by exploiting a flaw that exhausts resources (CPU, memory, bandwidth, connections).
- A Distributed DoS (DDoS) uses many compromised machines (a botnet) so that blocking one source is not enough.
- Examples: SYN flood, HTTP flood, Slowloris, amplification attacks.
- Mitigation: rate limiting, load balancers, CDN and DDoS protection services, firewalls and traffic filtering, and over-provisioned or auto-scaling capacity.

**2. Digital Signatures (4 marks)**

- A cryptographic mechanism that proves who created or approved a message or document, and that it has not been altered.
- The sender creates a hash (digest) of the message and encrypts it with their **private key**. This is the signature.
- The receiver decrypts the signature with the sender's **public key** and compares it with their own hash of the message. If the hashes match, the message is intact and came from the key holder.
- Provides **authentication**, **integrity** and **non-repudiation**.
- Public keys are trusted through certificates issued by a Certificate Authority.
- Uses include TLS certificates, code signing and signed documents or emails.

**3. Firewalls (4 marks)**

- A security device or software that monitors and controls network traffic according to a set of rules. It sits between a trusted network and an untrusted network such as the internet.
- Types: packet filtering, stateful inspection, application-layer (proxy) firewalls, and Web Application Firewalls (WAF) that inspect HTTP traffic for attacks such as SQL injection and XSS.
- Can be hardware or software, and network based or host based.
- Best practice is a default-deny rule set that only allows required ports and services.
- A firewall is one layer of defence in depth. It does not replace secure coding.

---

## QUESTION 2

### Q 2(a) - Frameworks (11 marks)

**Three advantages (6 marks)**

1. **Faster development and code reuse.** The framework supplies tested components (routing, validation, database access, sessions, form helpers, file upload). Developers write business logic rather than re-implementing common features. This shortens delivery time and reduces cost.
2. **Built-in security features.** CodeIgniter 4 provides CSRF protection, output escaping (`esc()`), input validation, Query Builder with bound parameters (protects against SQL injection), secure session handling and password hashing support. These are written and reviewed by many people, so they are generally safer than home-grown code.
3. **Structure, maintainability and teamwork.** A framework enforces a consistent MVC structure and naming conventions. New developers find code where they expect it. Separation of concerns makes testing and change easier. A framework also has documentation and a community, and regular security patches.

**Glue versus Full-Stack (2 marks)**

- Full-stack frameworks (CodeIgniter, Laravel, Symfony) provide most components in one package. Glue frameworks (for example Slim or Flask-style micro frameworks) combine separately chosen libraries.
- **Opinion:** a full-stack framework is more desirable for most business web applications. Components are designed to work together, behave consistently, and are maintained together, which gives faster development and a smaller attack surface from mismatched libraries. A glue approach is better where very specific components are needed or the application is small, but it needs more integration effort and more dependency management.

**MVC: web or desktop (3 marks)**

- MVC is better suited to **web applications**.
- The web request-response cycle maps naturally onto it: a request arrives, a Controller handles it, the Model gets data, and a View returns the response.
- HTTP is stateless, so each request is a clean cycle. This keeps components loosely coupled and easy to test.
- Different teams can work on the View (front end) and Model (back end) at the same time.
- Desktop applications are event-driven and keep long-lived state. The View and Model are updated continuously, so variations such as MVP or MVVM are often a better fit. MVC can still be used on the desktop, but it is less natural.

---

### Q 2(b) - Add to Shopping Cart: flow of control (17 marks)

**Flow of control (8 marks)**

1. The user clicks "Add to Cart" on a product page (View). The browser sends `POST /cart/add` with the product id and quantity (including the CSRF token).
2. The Router maps `cart/add` to `Cart::add`. A Filter (for example CSRF) runs before the Controller.
3. The **Controller** validates the input (id is numeric, quantity is within a sensible range).
4. The Controller calls the **Model** (`ProductModel`) to check that the product exists, is in stock and to fetch the current price. The price always comes from the database, never from the browser.
5. The Controller updates the cart held in **session data** (add the item, or increase the quantity if it is already there).
6. The Controller either redirects to `/cart` (Post/Redirect/Get) or loads the cart **View** with the cart data.
7. The **View** displays the items, quantities and total, with output escaped. The response is returned to the browser.

Model returns data to Controller. Controller passes data to View. The View never talks to the Model directly.

**Session data (4 marks)**

- CodeIgniter 4 sessions are managed by the `session` service. The browser only holds a session id cookie. The data is stored on the server (files, database, Redis, etc., set in `Config\Session`).
- The cart is stored as an array under a session key, keyed by product id. It stores the product id and quantity. Prices are re-read from the database when the order is totalled.
- Session settings that matter for security: regenerate the session id at login (`session()->regenerate()`), set a timeout, and use secure and HttpOnly cookies over HTTPS.
- For a logged-in customer the cart can be saved to the database so it survives the end of the session.

**Code snippets (5 marks)**

Route:

```php
// app/Config/Routes.php
$routes->get('cart', 'Cart::index');
$routes->post('cart/add', 'Cart::add');
```

Controller:

```php
<?php

namespace App\Controllers;

use App\Models\ProductModel;

class Cart extends BaseController
{
    public function add()
    {
        $rules = [
            'product_id' => 'required|is_natural_no_zero',
            'quantity'   => 'required|is_natural_no_zero|less_than_equal_to[10]',
        ];

        if (! $this->validate($rules)) {
            return redirect()->back()->with('errors', $this->validator->getErrors());
        }

        $id  = (int) $this->request->getPost('product_id');
        $qty = (int) $this->request->getPost('quantity');

        $product = (new ProductModel())->find($id);

        if ($product === null) {
            return redirect()->back()->with('errors', ['Product not found']);
        }

        $session = session();
        $cart    = $session->get('cart') ?? [];

        if (isset($cart[$id])) {
            $cart[$id]['quantity'] += $qty;
        } else {
            $cart[$id] = ['product_id' => $id, 'quantity' => $qty];
        }

        $session->set('cart', $cart);

        return redirect()->to('/cart');
    }

    public function index()
    {
        $cart  = session()->get('cart') ?? [];
        $model = new ProductModel();
        $items = [];
        $total = 0.0;

        foreach ($cart as $line) {
            $product = $model->find($line['product_id']);
            $lineTotal = $product['price'] * $line['quantity'];
            $total += $lineTotal;
            $items[] = [
                'name'     => $product['name'],
                'quantity' => $line['quantity'],
                'price'    => $product['price'],
                'total'    => $lineTotal,
            ];
        }

        return view('cart/index', ['items' => $items, 'total' => $total]);
    }
}
```

View (fragment):

```php
<?= form_open('cart/add') ?>
    <input type="hidden" name="product_id" value="<?= esc($product['id']) ?>">
    <input type="number" name="quantity" value="1" min="1" max="10">
    <button type="submit">Add to Cart</button>
<?= form_close() ?>
```

---

### Q 2(c) - URI routing in CI4 (5 marks)

- Routing maps a URI (and HTTP verb) to a Controller method. In CI4 routes are defined in `app/Config/Routes.php`.
- CI4 has **auto-routing disabled by default** (improved mode is available). Defining routes explicitly is the recommended and more secure approach, because only exposed methods are reachable.
- Routes can be limited to an HTTP verb: `get()`, `post()`, `put()`, `delete()`, or `match()` for several.
- **Placeholders** capture URI segments and pass them as method arguments: `(:num)`, `(:alpha)`, `(:alphanum)`, `(:segment)`, `(:any)`.
- **Route groups** share a prefix and filters. **Named routes** and `route_to()` avoid hard-coded URLs. `resource()` creates a full set of RESTful routes. A `Filter` can be attached to a route (for example an `auth` filter).

```php
// Static route
$routes->get('/', 'Home::index');

// Placeholder: /products/12 passes 12 to show($id)
$routes->get('products/(:num)', 'Products::show/$1');

// POST route
$routes->post('cart/add', 'Cart::add');

// Group with a filter
$routes->group('admin', ['filter' => 'auth'], static function ($routes) {
    $routes->get('dashboard', 'Admin\Dashboard::index');
});

// Named route
$routes->get('login', 'Auth::login', ['as' => 'login']);

// RESTful resource
$routes->resource('orders');
```

---

## QUESTION 3

### Q 3(a) - Three OWASP Top 10 threats (9 marks)

The categories below appear in the OWASP Top 10 (2021 edition). The 2025 edition changes the order and some names, so state the edition used in the exam.

**1. Injection (A03:2021)**

- Untrusted data is sent to an interpreter as part of a command or query (SQL, OS command, LDAP, NoSQL). The interpreter runs the attacker's input as code.
- Impact: data theft, modification or deletion, authentication bypass, and in some cases full server compromise.

**2. Broken Access Control (A01:2021)**

- Users can act outside their intended permissions. Examples: changing an id in the URL to view another user's order (Insecure Direct Object Reference), accessing admin pages without being admin, privilege escalation.
- Impact: exposure of customer data, fraud, and unauthorised changes. This is the most common risk in the list.

**3. Cryptographic Failures (A02:2021)**

- Sensitive data (passwords, card numbers, personal data) is not protected in transit or at rest. Examples: no HTTPS, weak or outdated algorithms, unsalted MD5 or SHA-1 password hashes, hard-coded keys.
- Impact: data breach, identity theft, regulatory penalties (GDPR) and loss of customer trust.

---

### Q 3(b) - Two attack scenarios and preventions (16 marks)

**Threat 1: Injection (SQL Injection)**

*Attack scenario (8 marks)*

- A shop has a login form. The code builds the query by joining strings:

```php
$sql = "SELECT * FROM users WHERE email = '" . $_POST['email'] . "' AND password = '" . $_POST['password'] . "'";
```

- The attacker enters `' OR '1'='1' --` as the email. The query becomes:

```sql
SELECT * FROM users WHERE email = '' OR '1'='1' --' AND password = ''
```

- The condition is always true and the rest is commented out, so the attacker is logged in as the first user (often an administrator).
- A search box can be abused in the same way with `UNION SELECT` to read other tables such as customers and card details.

*Prevention (8 marks)*

- Use **parameterised queries / prepared statements**. In CodeIgniter 4 use the Query Builder or query bindings, which escape and bind the values:

```php
$user = $db->table('users')->where('email', $email)->get()->getRow();

$db->query('SELECT * FROM users WHERE email = ?', [$email]);
```

- **Validate input** on the server using an allow-list (type, length, format) with the CI4 validation library.
- Use **least privilege** for the database account (no DROP or admin rights for the web application user).
- Hide detailed database errors from users (production environment, log errors instead).
- Use a Web Application Firewall as an additional layer, and test with code review and security testing.

**Threat 2: Broken Access Control (IDOR)**

*Attack scenario (8 marks)*

- A logged-in customer views their order at `/orders/1001`.
- The attacker, logged in as a normal user, changes the URL to `/orders/1002`, `/orders/1003` and so on. The application only checks that the user is logged in, not that the order belongs to them.
- The attacker reads other customers' names, addresses and purchases. A script can enumerate every order within minutes.
- The same flaw lets the attacker open `/admin/users` directly, because the page is only hidden from the menu and not protected on the server.

*Prevention (8 marks)*

- **Deny by default.** Enforce authorisation on the server for every request. Hiding links is not security.
- **Check ownership** in the query or Model, not only that the user is logged in:

```php
$order = $orderModel
    ->where('id', $id)
    ->where('user_id', session()->get('user_id'))
    ->first();

if ($order === null) {
    throw \CodeIgniter\Exceptions\PageNotFoundException::forPageNotFound();
}
```

- Use **role-based access control** with CI4 **Filters** on route groups (for example an `admin` filter on `/admin/*`).
- Use unpredictable identifiers (UUIDs) as an additional measure.
- Log access control failures and alert on repeated attempts. Add automated tests for authorisation rules.

---

### Q 3(c) - Achieving TLS (8 marks)

TLS encrypts data between browser and server (confidentiality), detects tampering (integrity) and, through the server certificate, proves the identity of the server (authentication). HTTP over TLS is HTTPS.

**How TLS is achieved**

1. Obtain a **digital certificate** for the domain from a trusted Certificate Authority (for example Let's Encrypt, which is free and automated, or a commercial CA).
2. **Install the certificate and private key** on the web server or load balancer (Apache, Nginx, IIS) and enable HTTPS on port 443. Protect the private key with strict file permissions.
3. At connection time the **TLS handshake** takes place: the client and server agree a protocol version and cipher suite, the server presents its certificate, the client validates it against trusted CAs, and a shared session key is agreed (ephemeral key exchange). Data is then encrypted with that symmetric session key.

**How it can best be realised**

- Allow only **TLS 1.2 and 1.3**. Disable SSL 2/3 and TLS 1.0/1.1. Use strong cipher suites with forward secrecy.
- **Redirect all HTTP to HTTPS** (301) and enable **HSTS** (`Strict-Transport-Security`) so browsers always use HTTPS.
- In CodeIgniter 4 set `public bool $forceGlobalSecureRequests = true;` in `Config\App`, and set the `baseURL` to `https://`.
- Set the **Secure** and **HttpOnly** flags on session and other cookies.
- Automate **certificate renewal** (for example certbot) and monitor expiry. Use a complete certificate chain.
- Avoid mixed content (all scripts, images and styles loaded over HTTPS).
- Test the configuration with a tool such as Qualys SSL Labs.
- Where the application sits behind a load balancer, either terminate TLS at the balancer and secure the internal link, or use end-to-end TLS.

---

## QUESTION 4

The table in the paper is a sample. The code below generates its own random values in the range 1-100, so its output will differ from the printed table each time it runs. The worked results at the end are calculated from the table printed in the paper.

### Q 4(a) - Represent the table (8 marks)

An associative array: car name maps to an associative array of month name to sales figure.

```php
<?php

declare(strict_types=1);

$months = [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December',
];

$carNames = [
    'Aston Martin', 'Bentley', 'BMW', 'Daewoo', 'Ford',
    'Honda', 'Jaguar', 'Kia', 'Mazda', 'Nissan',
];

$cars = [];

foreach ($carNames as $car) {
    foreach ($months as $month) {
        $cars[$car][$month] = random_int(1, 100);
    }
}
```

### Q 4(b) - Average per car, 2 decimal places (6 marks)

```php
$averages = [];

foreach ($cars as $car => $sales) {
    $averages[$car] = array_sum($sales) / count($sales);
}

foreach ($averages as $car => $average) {
    echo $car . ': ' . number_format($average, 2) . PHP_EOL;
}
```

### Q 4(c) - HTML table with red and green figures (6 marks)

A figure below the car's average is red. Otherwise it is green.

```php
echo '<table border="1" cellpadding="4">';
echo '<tr><th>Car</th>';

foreach ($months as $month) {
    echo '<th>' . htmlspecialchars($month) . '</th>';
}

echo '<th>Average</th></tr>';

foreach ($cars as $car => $sales) {
    echo '<tr><td>' . htmlspecialchars($car) . '</td>';

    foreach ($sales as $figure) {
        $colour = ($figure < $averages[$car]) ? 'red' : 'green';
        echo '<td style="color:' . $colour . ';">' . $figure . '</td>';
    }

    echo '<td>' . number_format($averages[$car], 2) . '</td></tr>';
}

echo '</table>';
```

### Q 4(d) - Most popular car for each month (6 marks)

For each month, find the car with the highest figure.

```php
echo '<table border="1" cellpadding="4">';
echo '<tr><th>Month</th><th>Most popular car</th><th>Sold</th></tr>';

foreach ($months as $month) {
    $bestCar   = '';
    $bestSales = 0;

    foreach ($cars as $car => $sales) {
        if ($sales[$month] > $bestSales) {
            $bestSales = $sales[$month];
            $bestCar   = $car;
        }
    }

    echo '<tr><td>' . $month . '</td><td>' . htmlspecialchars($bestCar)
        . '</td><td>' . $bestSales . '</td></tr>';
}

echo '</table>';
```

### Q 4(e) - Rank each car 1-10 over the 12 months (7 marks)

Popularity is measured by the total sales over the 12 months. Sort the totals in descending order and number them from 1 to 10.

```php
$totals = [];

foreach ($cars as $car => $sales) {
    $totals[$car] = array_sum($sales);
}

arsort($totals);

echo '<table border="1" cellpadding="4">';
echo '<tr><th>Rank</th><th>Car</th><th>Total sold</th></tr>';

$rank = 1;

foreach ($totals as $car => $total) {
    echo '<tr><td>' . $rank . '</td><td>' . htmlspecialchars($car)
        . '</td><td>' . $total . '</td></tr>';
    $rank++;
}

echo '</table>';
```

If two cars have the same total, they may be given the same rank. State the tie rule used.

---

## Worked results for the table printed in the paper

**Q 4(b) - Averages (2 decimal places)**

| Car | Total | Average |
|---|---|---|
| Aston Martin | 671 | 55.92 |
| Bentley | 867 | 72.25 |
| BMW | 493 | 41.08 |
| Daewoo | 648 | 54.00 |
| Ford | 697 | 58.08 |
| Honda | 619 | 51.58 |
| Jaguar | 716 | 59.67 |
| Kia | 711 | 59.25 |
| Mazda | 728 | 60.67 |
| Nissan | 762 | 63.50 |

**Q 4(d) - Most popular car each month**

| Month | Car | Sold |
|---|---|---|
| January | Jaguar | 97 |
| February | Bentley | 94 |
| March | Bentley | 100 |
| April | Bentley | 99 |
| May | Daewoo | 96 |
| June | Bentley | 97 |
| July | Bentley | 99 |
| August | Ford | 92 |
| September | Daewoo | 93 |
| October | Kia | 92 |
| November | Mazda | 92 |
| December | Ford | 91 |

**Q 4(e) - Popularity ranking**

| Rank | Car | Total |
|---|---|---|
| 1 | Bentley | 867 |
| 2 | Nissan | 762 |
| 3 | Mazda | 728 |
| 4 | Jaguar | 716 |
| 5 | Kia | 711 |
| 6 | Ford | 697 |
| 7 | Aston Martin | 671 |
| 8 | Daewoo | 648 |
| 9 | Honda | 619 |
| 10 | BMW | 493 |
