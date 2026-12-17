const actions = new WeakSet(), notices = new WeakSet()
export function Action(label, variant) {
  const action = {label, variant}
  actions.add(action)
  return action
}
export function Notice(message) {
  const notice = {role:'alert', message}
  notices.add(notice)
  return notice
}
export const isAction = value => actions.has(value)
export const isNotice = value => notices.has(value)
