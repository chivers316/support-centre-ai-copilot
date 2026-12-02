import Icon from "./Icon.jsx";

function Sidebar({
  documents,
  selectedDocuments,
  suggestedQuestions,
  onToggleDocument,
  onDeleteDocument,
  onUploadFile,
  onSelectQuestion
}) {
  return (
    <aside className="flex max-h-[42vh] w-full shrink-0 flex-col overflow-y-auto border-b border-slate-800 bg-slate-950 px-4 py-5 text-white md:max-h-none md:w-72 md:border-b-0 md:border-r lg:w-80 lg:px-5">
      <div className="mb-4 flex items-center justify-between">
        <div>
          <p className="text-[11px] font-semibold uppercase tracking-[0.18em] text-indigo-300">
            Knowledge base
          </p>
          <h2 className="mt-1 text-lg font-semibold">Documents</h2>
        </div>
        <span className="rounded-full bg-white/10 px-2.5 py-1 text-xs font-medium text-slate-300">
          {documents.length}
        </span>
      </div>

      <div className="min-h-0 space-y-1 overflow-y-auto pr-1">
        {documents.length === 0 && (
          <p className="rounded-xl border border-dashed border-slate-700 px-3 py-4 text-sm text-slate-400">
            No documents yet. Upload a PDF to get started.
          </p>
        )}

        {documents.map((document) => (
          <div
            key={document}
            className="group flex items-center gap-2 rounded-xl px-2.5 py-2 transition hover:bg-white/[0.06]"
          >
            <label className="flex min-w-0 flex-1 cursor-pointer items-center gap-2.5">
              <input
                type="checkbox"
                checked={selectedDocuments.includes(document)}
                onChange={() => onToggleDocument(document)}
                className="h-4 w-4 shrink-0 cursor-pointer rounded border-slate-600 bg-slate-800 accent-indigo-500 focus:ring-2 focus:ring-indigo-400"
              />
              <Icon name="document" className="h-4 w-4 shrink-0 text-slate-400" />
              <span className="truncate text-sm text-slate-200" title={document}>
                {document}
              </span>
            </label>

            <button
              type="button"
              onClick={() => onDeleteDocument(document)}
              className="rounded-lg p-1.5 text-slate-500 opacity-100 transition hover:bg-rose-500/10 hover:text-rose-300 sm:opacity-0 sm:group-hover:opacity-100 sm:focus:opacity-100"
              title="Delete document"
              aria-label={`Delete ${document}`}
            >
              <Icon name="trash" className="h-4 w-4" />
            </button>
          </div>
        ))}
      </div>

      <label className="mt-4 flex cursor-pointer items-center justify-center gap-2 rounded-xl bg-indigo-500 px-4 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-indigo-400 focus-within:ring-2 focus-within:ring-indigo-300 focus-within:ring-offset-2 focus-within:ring-offset-slate-950">
        <Icon name="upload" className="h-4 w-4" />
        Upload PDF
        <input
          type="file"
          accept=".pdf"
          className="sr-only"
          onChange={onUploadFile}
        />
      </label>

      <div className="my-5 border-t border-slate-800" />

      <div className="mb-2">
        <h2 className="text-sm font-semibold text-slate-100">
          Suggested questions
        </h2>
        <p className="mt-1 text-xs text-slate-400">
          Choose a prompt to get started
        </p>
      </div>
      <select
        className="w-full rounded-xl border border-slate-700 bg-slate-900 px-3 py-2.5 text-sm text-slate-200 outline-none transition focus:border-indigo-400 focus:ring-2 focus:ring-indigo-400/20"
        onChange={(event) => onSelectQuestion(event.target.value)}
        defaultValue=""
        aria-label="Suggested questions"
      >
        <option value="">Select a question...</option>
        {suggestedQuestions.map((suggestedQuestion) => (
          <option key={suggestedQuestion} value={suggestedQuestion}>
            {suggestedQuestion}
          </option>
        ))}
      </select>
    </aside>
  );
}

export default Sidebar;
