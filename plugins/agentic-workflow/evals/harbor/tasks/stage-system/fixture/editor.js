import {Action, InlineError} from './ui.js'
export const errorState = message => [InlineError(message), Action('Retry', 'secondary')]
