export default function Button({ children, onClick, type = "button", className = "", disabled = false }) {
  return (
    <button
      type={type}
      onClick={onClick}
      disabled={disabled}
      className={`
        bg-[var(--color-cleanos-orange)] 
        text-white 
        font-mono 
        uppercase 
        font-bold 
        py-4 
        px-8 
        rounded-[20px] 
        transition-colors 
        hover:bg-[#e64a19] 
        disabled:opacity-50 
        disabled:cursor-not-allowed
        ${className}
      `}
      style={{ boxShadow: 'none' }}
    >
      {children}
    </button>
  );
}
