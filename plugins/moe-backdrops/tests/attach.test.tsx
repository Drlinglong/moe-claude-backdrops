import { expect, test } from 'claude-code/testing'

const REASON = 'no attached desktop or mobile client draws themes yet; the theme stands and draws when one attaches'

for (const surface of ['desktop', 'mobile'] as const) {
  test(`the status line clears when a ${surface} client attaches`, async ($, on) => {
    const lines: (string | undefined)[] = []

    on('store.get', () => ({ value: undefined }))
    on('theme.set', () => ({ value: { isDrawn: false, requestId: 'theme', reason: REASON } }))
    on('ui.status', (_, e) => {
      lines.push(e.text)
      return { value: undefined }
    })
    on('command.register', () => ({ value: { command: 'moe' } }))
    on('session.start', (_, e) => ({ cwd: e.cwd }))
    on('session.attach', (_, e) => ({ clientId: e.clientId }))

    await $.session.start({ cwd: '/', surface, isInteractive: true })
    expect(lines).toEqual([REASON])

    await $.session.attach({ surface, clientId: `${surface}:default` })
    expect(lines).toEqual([REASON, undefined])
  })
}

test('a drawn theme leaves the status line alone', async ($, on) => {
  const lines: (string | undefined)[] = []

  on('store.get', () => ({ value: undefined }))
  on('theme.set', () => ({ value: { isDrawn: true, requestId: 'theme' } }))
  on('ui.status', (_, e) => {
    lines.push(e.text)
    return { value: undefined }
  })
  on('command.register', () => ({ value: { command: 'moe' } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))

  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  expect(lines).toEqual([])
})
