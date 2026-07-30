module.exports = (app) => {
  const notes = require("../controllers/note.controller.js");

  // Create a new Note
  app.post("/notes", notes.create);

  // Retrieve all Notes
  app.get("/notes", notes.findAll);

  // Retrieve a single Note with noteId
  app.get("/notes/:noteId", notes.findOne);

  // Update a Note with noteId
  app.put("/notes/:noteId", notes.update);

  // Delete a Note with noteId
  app.delete("/notes/:noteId", notes.delete);

  // Delete all Notes
  app.delete("/notes", notes.deleteAll);

  // ✅ New search route
  app.get("/notes/search", notes.searchNotes);
};
