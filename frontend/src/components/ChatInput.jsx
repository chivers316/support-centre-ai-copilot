import Icon from "./Icon.jsx";

function ChatInput({ question, onQuestionChange, onSubmit }) {
  return (
    <div className="shrink-0 border-t border-slate-200 bg-white/90 px-4 py-4 backdrop-blur sm:px-6">
      <div className="mx-auto max-w-4xl">
        <div className="flex items-center gap-2 rounded-2xl border border-slate-200 bg-white p-2 shadow-sm transition focus-within:border-indigo-300 focus-within:ring-4 focus-within:ring-indigo-100">
          <input
            className="min-w-0 flex-1 bg-transparent px-3 py-2 text-sm text-slate-800 outline-none placeholder:text-slate-400"
            placeholder="Ask a question about your documents..."
            value={question}
            onChange={(event) => onQuestionChange(event.target.value)}
            onKeyDown={(event) => {
              if (event.key === "Enter" && !event.shiftKey) {
                event.preventDefault();
                onSubmit();
              }
            }}
            aria-label="Ask a question"
          />
          <button
            type="button"
            className="flex shrink-0 items-center gap-2 rounded-xl bg-indigo-600 px-4 py-2.5 text-sm font-semibold text-white transition hover:bg-indigo-500 focus:outline-none focus:ring-2 focus:ring-indigo-400 focus:ring-offset-2 disabled:cursor-not-allowed disabled:bg-slate-300"
            onClick={onSubmit}
            disabled={!question.trim()}
          >
            <span className="hidden sm:inline">Send</span>
            <Icon name="send" className="h-4 w-4" />
          </button>
        </div>
        <p className="mt-2 text-center text-[11px] text-slate-400">
          Answers are generated from your selected documents
        </p>
      </div>
    </div>
  );
}

export default ChatInput;
