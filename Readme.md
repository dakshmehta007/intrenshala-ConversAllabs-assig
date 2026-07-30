# EasyNotes Application

A RESTful CRUD API for a simple Note‑Taking application built using **Node.js** and **Express**.  
Originally designed with **MongoDB**, this version demonstrates an AI‑driven code modification workflow where the database layer is replaced by an **in‑memory store** for demonstration purposes.

---

## 🧩 Architecture

The application follows a **Model–Controller–Route (MCR)** architecture:

| Layer | Description |
|-------|--------------|
| **Model** | Defines the data structure. In this demo, `note.model.js` uses an in‑memory array instead of MongoDB for simplicity. |
| **Controller** | Contains business logic for CRUD operations and the new `/notes/search` endpoint. |
| **Routes** | Maps HTTP endpoints to controller functions. All routes are registered inside `note.routes.js`. |
| **Server** | `server.js` initializes Express, loads routes, and starts the server on port 3000. |

This modular structure ensures separation of concerns and makes the code easy to extend or migrate back to MongoDB later.

---

## 🤖 Agent Workflow

The AI coding agent automatically:
1. **Explored the repository** to locate model, controller, and route files.
2. **Added new fields** — `tags` and `category` — to the note schema.
3. **Implemented a new endpoint** `/notes/search` supporting query, tag, and category filters.
4. **Adapted the code** to run without MongoDB by replacing database calls with an in‑memory array.
5. **Validated functionality** through test commands (`curl`/Postman) showing successful creation and search of notes.

This workflow demonstrates autonomous code understanding, modification, and testing within an existing Node.js project.

---

## 🧭 Repository Exploration

The agent navigated the following structure:

