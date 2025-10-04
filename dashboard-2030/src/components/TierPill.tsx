import { getTierColor } from '../utils/formatting'

interface TierPillProps {
  tier: string
  severity?: number
}

export const TierPill = ({ tier, severity }: TierPillProps) => {
  return (
    <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getTierColor(tier)}`}>
      {tier}
      {severity !== undefined && (
        <span className="ml-1 text-xs opacity-90">({severity})</span>
      )}
    </span>
  )
}
