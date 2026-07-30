const notes = require("../models/note.model.js");

// Create a new Note
exports.create = (req, res) => {
  const note = {
    id: notes.length + 1,
    title: req.body.title,
    content: req.body.content,
    tags: req.body.tags || [],
    category: req.body.category || "",
  };
  notes.push(note);
  res.send(note);
};

// Retrieve all Notes
exports.findAll = (req, res) => {
  res.send(notes);
};

// Retrieve a single Note
exports.findOne = (req, res) => {
  const note = notes.find((n) => n.id == req.params.noteId);
  if (!note) return res.status(404).send({ message: "Note not found" });
  res.send(note);
};

// Update a Note
exports.update = (req, res) => {
  const note = notes.find((n) => n.id == req.params.noteId);
  if (!note) return res.status(404).send({ message: "Note not found" });
  note.title = req.body.title || note.title;
  note.content = req.body.content || note.content;
  note.tags = req.body.tags || note.tags;
  note.category = req.body.category || note.category;
  res.send(note);
};

// Delete a Note
exports.delete = (req, res) => {
  const index = notes.findIndex((n) => n.id == req.params.noteId);
  if (index === -1) return res.status(404).send({ message: "Note not found" });
  notes.splice(index, 1);
  res.send({ message: "Note deleted successfully!" });
};

// Delete all Notes
exports.deleteAll = (req, res) => {
  notes.length = 0;
  res.send({ message: "All notes deleted successfully!" });
};

// Search Notes
exports.searchNotes = (req, res) => {
  const { query, tag, category } = req.query;
  let results = notes;

  if (query)
    results = results.filter(
      (n) => n.content.includes(query) || n.title.includes(query),
    );
  if (tag) results = results.filter((n) => n.tags.includes(tag));
  if (category) results = results.filter((n) => n.category === category);

  res.send(results);
};
