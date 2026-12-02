# E-Commerce Product Catalog

A full-stack, production-style product catalog application with search, filtering,
sorting, and server-side pagination — built with **React, Node.js, Express, and MongoDB**.

---

## 1. Overview

This project is a scalable catalog backend + frontend similar to what powers the
"browse products" section of a real e-commerce site. It's designed to demonstrate
real-world backend practices (layered architecture, validation, indexing, rate
limiting) alongside a clean, responsive React UI.

---

## 2. Features

- 🔍 Full-text product search (name + description), case-insensitive
- 🎛️ Filtering by category, brand, price range, and minimum rating
- ↕️ Sorting: Newest, Price Low→High, Price High→Low, Top Rated
- 📄 Server-side pagination (never loads the whole catalog into the browser)
- 🗄️ MongoDB indexes tuned for the exact queries the app runs
- ✅ Input validation & sanitization on every write endpoint
- 🛡️ Helmet, CORS, and rate limiting on the API
- ⚠️ Centralized error handling with consistent JSON error shapes
- 📱 Responsive UI (desktop / tablet / mobile)
- 🌱 One-command database seeding with 40 realistic products

---

## 3. Tech Stack

**Frontend:** React 18, Vite, React Router, Axios, plain CSS (design tokens)
**Backend:** Node.js, Express 4, MongoDB, Mongoose
**Backend utilities:** dotenv, cors, helmet, express-rate-limit, express-validator, express-mongo-sanitize, morgan

---

## 4. Architecture

```
Client (React)  --HTTP-->  Express Routes  -->  Controllers  -->  Mongoose Models  -->  MongoDB
                                 ↑
                       Validation & Security Middleware
```

Business logic never lives in `server.js` — it's split into routes, controllers,
models, and middleware so each file has one job.

---

## 5. Folder Structure

```
ecommerce-product-catalog/
├── client/                  # React frontend (Vite)
│   ├── src/
│   │   ├── components/      # Navbar, ProductCard, SearchBar, FilterSidebar, Pagination, Loading
│   │   ├── pages/           # Home, Products, ProductDetails, NotFound
│   │   ├── services/api.js  # Centralized Axios API client
│   │   ├── App.jsx / main.jsx / index.css
│   ├── index.html
│   ├── vite.config.js
│   └── .env.example
│
├── server/                  # Express backend
│   ├── config/db.js
│   ├── controllers/productController.js
│   ├── middleware/{errorMiddleware.js, validationMiddleware.js}
│   ├── models/Product.js
│   ├── routes/productRoutes.js
│   ├── utils/seedProducts.js
│   ├── server.js
│   └── .env.example
│
├── README.md
└── .gitignore
```

---

## 6. MongoDB Schema

`Product`:

| Field       | Type   | Rules                                   |
|-------------|--------|------------------------------------------|
| name        | String | required, max 150 chars                  |
| description | String | required, max 2000 chars                 |
| price       | Number | required, min 0                          |
| category    | String | required, one of Electronics/Fashion/Home/Sports/Books |
| brand       | String | required                                 |
| image       | String | URL, has a default placeholder           |
| rating      | Number | 0–5, default 0                           |
| stock       | Number | required, min 0, default 0               |
| createdAt / updatedAt | Date | auto (timestamps: true)       |

**Indexes and why each exists:**

1. **Text index on `name` + `description`** (name weighted higher) — powers `?search=`
   without scanning every document with a regex.
2. **`category`** — the most common filter; turns a collection scan into a B-tree lookup.
3. **`brand`** — same reasoning, used constantly as a filter.
4. **`price`** — needed for `minPrice`/`maxPrice` range queries and price-based sorting.
5. **`createdAt` (descending)** — powers the "Newest" sort efficiently.
6. **Compound `{ category: 1, price: 1 }`** — serves the very common "products in category X,
   sorted/filtered by price" pattern in a single index instead of two.

---

## 7. API Documentation

Base URL: `http://localhost:5000/api`

| Method | Endpoint                    | Description                          |
|--------|------------------------------|---------------------------------------|
| GET    | `/products`                 | List products (search/filter/sort/paginate) |
| GET    | `/products/:id`              | Get one product by id                |
| GET    | `/products/categories`      | Distinct categories + product counts |
| POST   | `/products`                  | Create a product                     |
| PUT    | `/products/:id`              | Update a product                     |
| DELETE | `/products/:id`              | Delete a product                     |

### `GET /products` query params

```
page       number   default 1
limit      number   default 12, max 100
search     string   full-text search on name + description
category   string   Electronics | Fashion | Home | Sports | Books
brand      string   case-insensitive exact match
minPrice   number
maxPrice   number
rating     number   minimum rating (0–5)
sort       string   price_asc | price_desc | newest | rating
```

Example:
```
GET /api/products?page=1&limit=12&search=phone&category=Electronics&sort=price_asc
```

Response shape:
```json
{
  "success": true,
  "products": [ ... ],
  "pagination": {
    "currentPage": 1,
    "totalPages": 5,
    "totalProducts": 50,
    "limit": 12
  }
}
```

### Error responses

```json
{ "success": false, "message": "Product not found" }
```

Handled cases: invalid MongoDB ObjectId, product not found, Mongoose validation
errors, duplicate key errors, unknown 500 errors, and unmatched routes (404).

---

## 8. Environment Variables

**server/.env** (copy from `server/.env.example`)
```
PORT=5000
MONGO_URI=mongodb://127.0.0.1:27017/ecommerce_catalog
CLIENT_URL=http://localhost:5173
NODE_ENV=development
```

**client/.env** (copy from `client/.env.example`)
```
VITE_API_URL=http://localhost:5000/api
```

---

## 9. Installation

You need **Node.js 18+** and either a **local MongoDB** install or a free
**MongoDB Atlas** cluster.

```bash
# 1. Backend
cd server
cp .env.example .env      # then edit MONGO_URI if needed
npm install

# 2. Frontend
cd ../client
cp .env.example .env
npm install
```

---

## 10. Running Locally

Open **two terminals**.

**Terminal 1 — backend** (from `server/`):
```bash
npm run dev
```
Runs at `http://localhost:5000`.

**Terminal 2 — frontend** (from `client/`):
```bash
npm run dev
```
Runs at `http://localhost:5173`.

Visit `http://localhost:5173` in your browser.

---

## 11. Database Seeding

From the `server/` folder, with your `.env` pointed at a running MongoDB:

```bash
npm run seed          # inserts 40 realistic products across 5 categories
npm run seed:destroy  # wipes the products collection
```

---

## 12. Screenshots

_Add screenshots here after running the app locally:_
- Home page with search
- Products page with filters + pagination
- Product details page

---

## 13. Future Improvements

- User authentication + admin-only product management routes
- Shopping cart and checkout flow
- Product reviews and Q&A
- Image upload (Cloudinary/S3) instead of external image URLs
- Redis caching for the categories endpoint and hot search queries
- Automated tests (Jest + Supertest for API, React Testing Library for UI)

---

## 14. Testing the API

### GET requests (browser or curl)
```bash
curl "http://localhost:5000/api/products"
curl "http://localhost:5000/api/products/<PRODUCT_ID>"
curl "http://localhost:5000/api/products?search=phone"
curl "http://localhost:5000/api/products?category=Electronics"
curl "http://localhost:5000/api/products?page=2&limit=12"
```

### POST / PUT / DELETE with Postman
1. **POST** `http://localhost:5000/api/products` → Body → raw → JSON:
   ```json
   {
     "name": "Test Product",
     "description": "A product created for testing",
     "price": 999,
     "category": "Electronics",
     "brand": "TestBrand",
     "stock": 10
   }
   ```
2. **PUT** `http://localhost:5000/api/products/<id from step 1>` → send any subset
   of fields to update (e.g. `{ "price": 899 }`).
3. **DELETE** `http://localhost:5000/api/products/<id>` → confirm the
   `{ "success": true, "message": "Product deleted successfully" }` response.
4. Try an invalid id (e.g. `/api/products/123`) to confirm the 404 error handling.

---

## 15. Resume Value

### Resume Project Title
**E-Commerce Product Catalog — Full-Stack MERN Application**

### Resume Description (ATS-friendly bullets)
- Built a full-stack product catalog using **React.js, Node.js, Express.js, and MongoDB**, implementing REST APIs with server-side **pagination, search, and multi-field filtering**
- Designed a **Mongoose schema with compound and text indexes** to optimize query performance for search, category/brand filtering, and price-range sorting across a 40+ product catalog
- Implemented **input validation, sanitization, rate limiting, and centralized error handling** using express-validator, helmet, and express-rate-limit to harden the API against invalid and malicious input

### Interview Explanation (1 minute)
"I built a full-stack product catalog app to practice real backend architecture,
not just CRUD. The React frontend calls a REST API built with Express and MongoDB.
The key challenge was making search, filtering, and pagination all work together
efficiently — so on the backend I built the query dynamically based on which
filters were present, added MongoDB indexes matching those exact query patterns
(a text index for search, single-field indexes for category/brand/price, and a
compound index for category+price together), and made sure pagination happens in
the database with `.skip()`/`.limit()` instead of loading everything into memory.
I also added validation and sanitization on every write endpoint, rate limiting,
and a centralized error handler so every error response has a consistent shape."

### 10 Likely Interview Questions & Simple Answers

1. **Why did you choose MongoDB over SQL for this project?**
   The product catalog has a flexible, document-like structure and the app is
   read-heavy with filtering — MongoDB's indexing and JSON-like documents map
   naturally to that, though a relational DB would work fine too.

2. **How does your search feature work?**
   I created a MongoDB text index on `name` and `description`, weighted so
   matches in the name rank higher, and query it with `$text: { $search }`.

3. **How do you implement pagination without loading all products?**
   The API accepts `page` and `limit`, converts them into `skip`/`limit` values
   passed to Mongoose, and runs `countDocuments` in parallel to compute total pages.

4. **Why use `.lean()` in your queries?**
   `.lean()` returns plain JavaScript objects instead of full Mongoose documents,
   which is faster and uses less memory for read-only responses like a list view.

5. **What's a compound index and why did you add one?**
   A compound index covers multiple fields together (I used `category + price`)
   so a common query pattern — filter by category, sort/filter by price — is
   served by one index instead of combining two separate ones.

6. **How do you handle invalid input?**
   `express-validator` validates and sanitizes every request body/param/query
   before it reaches a controller; failures return a 400 with field-level messages.

7. **How do you prevent NoSQL injection?**
   `express-mongo-sanitize` strips `$` and `.` characters from user input so
   attackers can't inject MongoDB operators through query params or body fields.

8. **What does your centralized error handler do?**
   Every controller calls `next(error)` on failure; one Express error-handling
   middleware turns Mongoose CastErrors, ValidationErrors, and duplicate-key
   errors into consistent `{ success: false, message }` JSON responses.

9. **How would you scale this for millions of products?**
   Keep pagination and indexing as-is, but add caching (e.g. Redis) for hot
   queries like categories, consider a dedicated search engine (Elasticsearch/Atlas
   Search) for complex search, and add read replicas for the database.

10. **What would you add next if you had more time?**
    Authentication with admin-only write routes, a shopping cart/checkout flow,
    image uploads instead of external URLs, and automated tests with Jest/Supertest.

---

## 16. Priorities Followed

Working code → clean architecture → beginner-friendly explanations → real-world
backend practices → scalable database design → professional UI → resume value.
