import ChatInput from "./ChatInput.jsx";
import DashboardCard from "./DashboardCard.jsx";
import Icon from "./Icon.jsx";

function ChatWindow({
  dashboard,
  messages,
  loading,
  question,
  onQuestionChange,
  onSubmit
}) {
  const dashboardCards = [
    { title: "Documents", value: dashboard?.documents ?? "—", icon: "document" },
    { title: "Knowledge chunks", value: dashboard?.chunks ?? "—", icon: "layers" },
    { title: "Questions asked", value: dashboard?.questionsAsked ?? "—", icon: "message" },
    {
      title: "Latest upload",
      value: dashboard?.latestUpload || "No uploads yet",
      icon: "clock"
    }
  ];

  return (
    <main className="flex min-h-0 min-w-0 flex-1 flex-col bg-slate-100">
      <section
        className="grid shrink-0 grid-cols-2 gap-3 p-4 pb-0 xl:grid-cols-4 xl:gap-4 xl:px-6 xl:pt-5"
        aria-label="Dashboard"
      >
        {dashboardCards.map((card) => (
          <DashboardCard
            key={card.title}
            title={card.title}
            value={card.value}
            icon={card.icon}
          />
        ))}
      </section>

      <div className="flex-1 overflow-y-auto px-4 py-5 sm:px-6 xl:px-10">
        <div className="mx-auto flex max-w-4xl flex-col gap-5">
          {messages.length === 0 && !loading && (
            <div className="flex min-h-48 flex-1 flex-col items-center justify-center py-10 text-center sm:min-h-64">
              <div className="mb-5 rounded-2xl bg-indigo-100 p-4 text-indigo-600">
                <Icon name="sparkles" className="h-8 w-8" />
              </div>
              <h2 className="text-xl font-semibold tracking-tight text-slate-900 sm:text-2xl">
                How can I help you today?
              </h2>
              <p className="mt-2 max-w-md text-sm leading-6 text-slate-500">
                Ask a question about your workplace documents. Answers are
                grounded in the documents you select.
              </p>
            </div>
          )}

          {messages.map((message, index) => {
            const isUser = message.role === "user";
            return (
              <div
                key={`${message.role}-${index}`}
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
          })}

          {loading && (
            <div className="flex items-end gap-3" role="status" aria-live="polite">
              <div className="mb-1 rounded-xl bg-indigo-600 p-2 text-white shadow-sm">
                <Icon name="assistant" className="h-4 w-4" />
              </div>
              <div className="flex items-center gap-2 rounded-2xl rounded-bl-md border border-slate-200 bg-white px-4 py-3 text-sm text-slate-500 shadow-sm">
                <span>Thinking</span>
                <span className="flex gap-1" aria-hidden="true">
                  <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-indigo-500" />
                  <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-indigo-500 [animation-delay:150ms]" />
                  <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-indigo-500 [animation-delay:300ms]" />
                </span>
              </div>
            </div>
          )}
        </div>
      </div>

      <ChatInput
        question={question}
        onQuestionChange={onQuestionChange}
        onSubmit={onSubmit}
      />
    </main>
  );
}

export default ChatWindow;
