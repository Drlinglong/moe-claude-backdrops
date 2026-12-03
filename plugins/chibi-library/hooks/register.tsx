import type { Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'
import { SCENE } from './scene.ts'

const SCENE_NAME = 'chibi-library'

// Warm cream by day; a lamp-lit glow around her by night.
const { theme, problems } = makeColors({
  label: 'Chibi library',
  roles: { accent: '#d9622b', danger: '#b3392f', success: '#4e7d3a', warning: '#a86f14', pro: '#7a4f94' },
  light: {
    gray: {
      anchors: {
        'surface-0': '#f1e0c6',
        'surface-1': '#f7ebd8',
        'surface-2': '#fbf4e8',
        'text-primary': '#2b1d14',
        'text-secondary': '#57402f',
        'text-muted': '#6b5443',
      },
    },
  },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#1b120d',
        'surface-1': '#241912',
        'surface-2': '#2c2017',
        'surface-3': '#33261c',
        'text-primary': '#f6e9d8',
        'text-secondary': '#d6c3ad',
        'text-muted': '#b3a08a',
      },
    },
  },
})

const LOOK: ThemeSetArgs = {
  colors: theme,
  backdrop: { scene: SCENE_NAME, glass: { blur: 18, opacity: 0.72 } },
}

const ALT = 'A chibi girl with long orange hair, a flower ornament and a black-and-white ribbon, peeking in from the corner of a cosy room with an arched window and a bookshelf'

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))

    if (unpainted !== undefined) {
      $.ui.toast(unpainted)
    }
    const set = await $.theme.set(LOOK)

    if (!set.isDrawn) {
      $.ui.status(set.reason)
    }

    return next(e)
  })

  // The backdrop draws one root Svg, so the drawing is simplified to fit its 131,072-character limit.
  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if ((e.surface !== 'desktop' && e.surface !== 'mobile') || e.props.scene !== SCENE_NAME) {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)

    return <Svg source={SCENE} alt={ALT} isInteractive />
  })
}
