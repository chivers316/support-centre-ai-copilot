import Icon from "./Icon.jsx";

function MessageBubble({ message }) {
  const isUser = message.role === "user";

  return (
    <div
      className={`flex items-end gap-2.5 sm:gap-3 ${
        isUser ? "justify-end" : "justify-start"
      }`}
    >
      {!isUser && (
        <div className="mb-1 rounded-xl bg-indigo-600 p-2 text-white shadow-sm">
          <Icon name="assistant" className="h-4 w-4" />
        </div>
      )}
      <div
        className={`max-w-[88%] rounded-2xl px-4 py-3 shadow-sm sm:max-w-[78%] sm:px-5 ${
          isUser
            ? "rounded-br-md bg-indigo-600 text-white"
            : "rounded-bl-md border border-slate-200 bg-white text-slate-800"
        }`}
      >
        <div
          className={`mb-1.5 text-xs font-semibold ${
            isUser ? "text-indigo-100" : "text-indigo-600"
          }`}
        >
          {isUser ? "You" : "Support Centre Copilot"}
        </div>
        <div className="whitespace-pre-wrap text-sm leading-6">
          {message.content}
        </div>
        {message.source && (
          <div className="mt-3 flex items-center gap-1.5 border-t border-slate-100 pt-2.5 text-xs text-slate-500">
            <Icon name="document" className="h-3.5 w-3.5 shrink-0" />
            <span className="truncate">{message.source}</span>
          </div>
        )}
      </div>
    </div>
  );
}

export default MessageBubble;
