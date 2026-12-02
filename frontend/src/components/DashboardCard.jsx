import Icon from "./Icon.jsx";

const iconColors = {
  document: "bg-sky-50 text-sky-600",
  layers: "bg-violet-50 text-violet-600",
  message: "bg-indigo-50 text-indigo-600",
  clock: "bg-amber-50 text-amber-600"
};

function DashboardCard({ title, value, icon }) {
  return (
    <article className="flex min-w-0 items-center gap-3 rounded-2xl border border-slate-200/80 bg-white p-3.5 shadow-sm transition hover:-translate-y-0.5 hover:shadow-md sm:p-4">
      <div
        className={`shrink-0 rounded-xl p-2.5 ${iconColors[icon] || "bg-slate-50 text-slate-600"}`}
      >
        <Icon name={icon} className="h-5 w-5" />
      </div>
      <div className="min-w-0">
        <h2 className="truncate text-xs font-medium text-slate-500 sm:text-sm">
          {title}
        </h2>
        <p
          className="mt-1 truncate text-base font-semibold text-slate-900 sm:text-lg"
          title={String(value)}
        >
          {value}
        </p>
      </div>
    </article>
  );
}

export default DashboardCard;
