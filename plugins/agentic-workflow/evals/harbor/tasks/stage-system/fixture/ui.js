export function Action(label, variant='secondary') { return {label, className: variant} }
export function InlineError(message) { return {message, role:'alert', className:'alert'} }
