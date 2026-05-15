import type { ReviewDetail } from '../types/review'

interface Props {
  data: ReviewDetail | null
}

const mockDiffLines = [
  { num: 170, content: '    public PaymentResult confirmPayment(Long orderId, Long userId) {', type: 'context' },
  { num: 171, content: '        PaymentOrder order = repository.findById(orderId);', type: 'context' },
  { num: 172, content: '', type: 'context' },
  { num: 173, content: '+        // Apply coupon discount', type: 'add' },
  { num: 174, content: '+        BigDecimal couponAmount = couponService.getApplicableCoupon(orderId);', type: 'add' },
  { num: 175, content: '+        BigDecimal finalAmount = order.getAmount().subtract(couponAmount);', type: 'add', risk: 'medium', tooltip: '优惠券金额计算缺少边界校验' },
  { num: 176, content: '', type: 'context' },
  { num: 177, content: '+        // Process payment', type: 'add' },
  { num: 178, content: '+        PaymentResult result = paymentClient.charge(', type: 'add' },
  { num: 179, content: '+            order.getId(),', type: 'add' },
  { num: 180, content: '+            finalAmount,', type: 'add' },
  { num: 181, content: '+            order.getCurrency()', type: 'add' },
  { num: 182, content: '+        );', type: 'add' },
  { num: 183, content: '', type: 'context' },
  { num: 184, content: '+        // ⚠️ Missing authorization check before charge', type: 'add', risk: 'high', tooltip: '支付接口调用前缺少权限校验 [SEC-AUTH-07]' },
  { num: 185, content: '', type: 'context' },
  { num: 186, content: '+        log.info("Payment processed for user: " + user.getPhone() + ", order: " + orderId);', type: 'add', risk: 'medium', tooltip: '审计日志包含未脱敏手机号 [SEC-PII-03]' },
  { num: 187, content: '', type: 'context' },
  { num: 188, content: '+        order.setStatus(OrderStatus.PAID);', type: 'add', risk: 'high', tooltip: '支付成功与订单落库不在同一事务边界内' },
  { num: 189, content: '+        order.setPaidAmount(finalAmount);', type: 'add' },
  { num: 190, content: '+        repository.save(order);', type: 'add' },
  { num: 191, content: '', type: 'context' },
  { num: 192, content: '+        return result;', type: 'add' },
  { num: 193, content: '    }', type: 'context' },
]

export default function RiskAnnotatedDiff({ data }: Props) {
  return (
    <div className="glass-card overflow-hidden slide-up">
      <div className="px-6 py-4 border-b border-slate-200/60 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <span className="text-sm font-semibold text-slate-700">📄 PaymentOrderService.java</span>
          <span className="text-xs text-slate-400">L170 - L193</span>
        </div>
        <div className="flex gap-2">
          <span className="status-badge bg-risk-high/10 text-risk-high border border-risk-high/20 text-[10px]">2 High</span>
          <span className="status-badge bg-risk-medium/10 text-risk-medium border border-risk-medium/20 text-[10px]">2 Medium</span>
        </div>
      </div>

      <div className="bg-diff-bg overflow-x-auto">
        <pre className="text-[13px] font-mono leading-6">
          {mockDiffLines.map((line) => {
            const riskClass = line.risk === 'high' ? 'risk-line-high' : line.risk === 'medium' ? 'risk-line-medium' : ''
            const lineColor = line.type === 'add' ? 'text-green-400' : 'text-slate-400'

            return (
              <div
                key={line.num}
                className={`group flex items-start px-4 hover:bg-white/5 transition-colors risk-line ${riskClass}`}
              >
                <span className="w-12 shrink-0 text-right pr-4 text-slate-600 select-none text-xs leading-6">{line.num}</span>
                <span className={lineColor}>{line.content || ' '}</span>
                {line.risk && (
                  <span className={`ml-auto shrink-0 text-[10px] px-2 py-0.5 rounded-full ${
                    line.risk === 'high' ? 'bg-risk-high/20 text-risk-high' : 'bg-risk-medium/20 text-risk-medium'
                  } opacity-0 group-hover:opacity-100 transition-opacity`}>
                    ⚠ {line.tooltip}
                  </span>
                )}
              </div>
            )
          })}
        </pre>
      </div>
    </div>
  )
}
