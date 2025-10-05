interface ProgressBarProps {
  label: string
  required: number
  existing: number
  unit: string
  className?: string
}

export const ProgressBar = ({ label, required, existing, unit, className = '' }: ProgressBarProps) => {
  const percentage = required > 0 ? Math.min((existing / required) * 100, 100) : 0
  const gap = Math.max(required - existing, 0)
  
  return (
    <div className={`space-y-2 ${className}`}>
      <div className="flex justify-between items-center">
        <span className="text-sm font-medium text-gray-700">{label}</span>
        <span className="text-sm text-gray-600">
          {existing.toLocaleString()} / {required.toLocaleString()} {unit}
        </span>
      </div>
      <div className="w-full bg-gray-200 rounded-full h-2.5">
        <div
          className={`h-2.5 rounded-full transition-all duration-300 ${
            percentage >= 100 ? 'bg-green-500' : 
            percentage >= 75 ? 'bg-yellow-500' : 
            percentage >= 50 ? 'bg-orange-500' : 'bg-red-500'
          }`}
          style={{ width: `${percentage}%` }}
        />
      </div>
      {gap > 0 && (
        <div className="text-xs text-red-600 font-medium">
          Gap: {gap.toLocaleString()} {unit} needed
        </div>
      )}
    </div>
  )
}
