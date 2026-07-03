const noteInput = document.getElementById("noteInput");
const saveNoteButton = document.getElementById("saveNoteButton");
const notesContainer = document.getElementById("notesContainer");
const statusMessage = document.getElementById("statusMessage");

async function fetchNotes() {
    const response = await fetch("/api/notes");
    if (!response.ok) {
        statusMessage.textContent = "Unable to load notes.";
        return;
    }
    const notes = await response.json();
    renderNotes(notes);
}

function renderNotes(notes) {
    if (notes.length === 0) {
        notesContainer.innerHTML = "<p class='empty'>No notes yet. Add one above.</p>";
        return;
    }

    notesContainer.innerHTML = notes
        .map((note) => {
            const created = new Date(note.created_at).toLocaleString();
            return `
                <article class="note-card">
                    <div class="note-meta">${created}</div>
                    <p>${escapeHtml(note.content)}</p>
                </article>
            `;
        })
        .join("");
}

function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

async function saveNote() {
    const content = noteInput.value.trim();
    if (!content) {
        statusMessage.textContent = "Please write a note before saving.";
        return;
    }

    saveNoteButton.disabled = true;
    statusMessage.textContent = "Saving note...";

    try {
        const response = await fetch("/api/notes", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({content}),
        });

        if (!response.ok) {
            const error = await response.json();
            statusMessage.textContent = error.error || "Failed to save note.";
            return;
        }

        noteInput.value = "";
        statusMessage.textContent = "Note saved.";
        await fetchNotes();
    } catch (err) {
        statusMessage.textContent = "Network error saving note.";
    } finally {
        saveNoteButton.disabled = false;
    }
}

saveNoteButton.addEventListener("click", saveNote);
window.addEventListener("load", fetchNotes);
