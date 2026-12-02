import { useCallback, useEffect, useRef, useState } from "react";
import ChatWindow from "./components/ChatWindow.jsx";
import Icon from "./components/Icon.jsx";
import Sidebar from "./components/Sidebar.jsx";

const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000"
).replace(/\/+$/, "");

const suggestedQuestions = [
  "How many days annual leave do employees get?",
  "What pension contribution does the company provide?",
  "Is MFA mandatory?",
  "How often must cyber security training be completed?",
  "Who provides internet access?"
];

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [documents, setDocuments] = useState([]);
  const [selectedDocuments, setSelectedDocuments] = useState([]);
  const [dashboard, setDashboard] = useState(null);
  const [notification, setNotification] = useState(null);
  const loadedDocuments = useRef([]);
  const hasLoadedDocuments = useRef(false);

  const loadDocuments = useCallback(async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/documents`);
      if (!response.ok) {
        throw new Error("Unable to load documents");
      }

      const data = await response.json();
      setDocuments(data.documents);
      const newDocuments = data.documents.filter(
        (document) => !loadedDocuments.current.includes(document)
      );
      if (!hasLoadedDocuments.current) {
        setSelectedDocuments(data.documents);
        hasLoadedDocuments.current = true;
      } else {
        setSelectedDocuments((previousDocuments) =>
          data.documents.filter(
            (document) =>
              previousDocuments.includes(document) ||
              newDocuments.includes(document)
          )
        );
      }
      loadedDocuments.current = data.documents;
    } catch (error) {
      console.error("Unable to load documents", error);
    }
  }, []);

  const loadDashboard = useCallback(async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/dashboard`);
      if (!response.ok) {
        throw new Error("Unable to load dashboard");
      }

      setDashboard(await response.json());
    } catch (error) {
      console.error("Unable to load dashboard", error);
    }
  }, []);

  useEffect(() => {
    const loadInitialData = async () => {
      await Promise.all([loadDocuments(), loadDashboard()]);
    };

    loadInitialData();
  }, [loadDocuments, loadDashboard]);

  useEffect(() => {
    if (!notification) return undefined;

    const timeout = window.setTimeout(() => {
      setNotification(null);
    }, 3500);

    return () => window.clearTimeout(timeout);
  }, [notification]);

  const askQuestion = async () => {
    if (!question.trim()) return;

    const currentQuestion = question;
    setMessages((previousMessages) => [
      ...previousMessages,
      { role: "user", content: currentQuestion }
    ]);
    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(`${API_BASE_URL}/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          question: currentQuestion,
          documents: selectedDocuments,
          history: messages
        })
      });

      const data = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(data.detail)
          ? data.detail.map((issue) => issue.msg).join("; ")
          : data.detail;
        throw new Error(
          typeof detail === "string"
            ? detail
            : `Chat request failed (${response.status}).`
        );
      }

      if (typeof data.answer !== "string" || !data.answer.trim()) {
        throw new Error("The assistant returned an empty answer.");
      }

      setMessages((previousMessages) => [
        ...previousMessages,
        {
          role: "assistant",
          content: data.answer,
          source: data.source
        }
      ]);
      await loadDashboard();
    } catch (error) {
      console.error("Unable to send question", error);
      const errorMessage = error instanceof Error
        ? error.message
        : "Please try again.";
      setMessages((previousMessages) => [
        ...previousMessages,
        {
          role: "assistant",
          content: `Unable to get an answer: ${errorMessage}`
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  const uploadFile = async (event) => {
    const input = event.currentTarget;
    const file = input.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(`${API_BASE_URL}/upload`, {
        method: "POST",
        body: formData
      });

      if (!response.ok) {
        throw new Error("Upload failed");
      }

      await response.json();
      await Promise.all([loadDocuments(), loadDashboard()]);
      setNotification({
        type: "success",
        message: `${file.name} uploaded successfully`
      });
    } catch (error) {
      console.error(error);
      setNotification({
        type: "error",
        message: "Upload failed. Please try again."
      });
    } finally {
      input.value = "";
    }
  };

  const deleteDocument = async (filename) => {
    const confirmed = window.confirm(`Delete ${filename}?`);
    if (!confirmed) return;

    try {
      const response = await fetch(
        `${API_BASE_URL}/documents/${encodeURIComponent(filename)}`,
        { method: "DELETE" }
      );

      if (!response.ok) {
        throw new Error("Delete failed");
      }

      await Promise.all([loadDocuments(), loadDashboard()]);
      setNotification({
        type: "success",
        message: `${filename} deleted`
      });
    } catch (error) {
      console.error(error);
      setNotification({
        type: "error",
        message: "Failed to delete document. Please try again."
      });
    }
  };

  const toggleDocument = (document) => {
    setSelectedDocuments((previousDocuments) => {
      if (previousDocuments.includes(document)) {
        return previousDocuments.filter((item) => item !== document);
      }

      return [...previousDocuments, document];
    });
  };

  return (
    <div className="flex h-screen flex-col overflow-hidden bg-slate-100 text-slate-900">
      <header className="z-10 flex shrink-0 items-center justify-between border-b border-slate-800 bg-slate-950 px-5 py-3 text-white shadow-sm">
        <div className="flex items-center gap-3">
          <div className="rounded-xl bg-indigo-500/15 p-2 text-indigo-300">
            <Icon name="assistant" className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-base font-semibold tracking-tight sm:text-lg">
              Support Centre Copilot
            </h1>
            <p className="hidden text-xs text-slate-400 sm:block">
              Your workplace knowledge assistant
            </p>
          </div>
        </div>
        <div className="flex items-center gap-2 rounded-full border border-emerald-400/20 bg-emerald-400/10 px-3 py-1.5 text-xs font-medium text-emerald-300">
          <span className="h-2 w-2 rounded-full bg-emerald-400" />
          Ready
        </div>
      </header>

      <div className="relative flex min-h-0 flex-1 flex-col md:flex-row">
        <Sidebar
          documents={documents}
          selectedDocuments={selectedDocuments}
          suggestedQuestions={suggestedQuestions}
          onToggleDocument={toggleDocument}
          onDeleteDocument={deleteDocument}
          onUploadFile={uploadFile}
          onSelectQuestion={setQuestion}
        />
        <ChatWindow
          dashboard={dashboard}
          messages={messages}
          loading={loading}
          question={question}
          onQuestionChange={setQuestion}
          onSubmit={askQuestion}
        />
        {notification && (
          <div
            role={notification.type === "error" ? "alert" : "status"}
            className={`absolute right-4 top-4 z-20 flex max-w-[calc(100%-2rem)] items-center gap-3 rounded-xl border px-4 py-3 text-sm shadow-lg ${
              notification.type === "error"
                ? "border-rose-200 bg-white text-rose-700"
                : "border-emerald-200 bg-white text-emerald-700"
            }`}
          >
            <span
              className={`h-2 w-2 shrink-0 rounded-full ${
                notification.type === "error" ? "bg-rose-500" : "bg-emerald-500"
              }`}
            />
            <span>{notification.message}</span>
            <button
              type="button"
              onClick={() => setNotification(null)}
              className="ml-2 rounded p-1 text-slate-400 hover:bg-slate-100 hover:text-slate-700"
              aria-label="Dismiss notification"
            >
              ×
            </button>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
