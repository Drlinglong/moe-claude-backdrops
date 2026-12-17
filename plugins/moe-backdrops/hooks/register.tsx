import type { Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'
import { SCENE as CHIBI_LIBRARY } from './scenes/chibi-library.ts'
import { SCENE as READING_LIBRARY } from './scenes/reading-library.ts'
import { SCENE as SUNFLOWER_FIELD } from './scenes/sunflower-field.ts'
import { SCENE as DATACENTER } from './scenes/datacenter.ts'

// Each scene is a backdrop of its own; /moe switches between them and the choice is kept across sessions.
const SCENES: Record<string, { label: string; source: string; alt: string }> = {
  'chibi-library': {
    label: 'Chibi library',
    source: CHIBI_LIBRARY,
    alt: 'A chibi girl with long orange hair, a flower ornament and a black-and-white ribbon, peeking in from the corner of a cosy room with an arched window and a bookshelf',
  },
  'reading-library': {
    label: 'Reading library',
    source: READING_LIBRARY,
    alt: 'A girl with long orange hair, a flower ornament and black and cream ribbons, standing in a cosy room holding a book in both hands',
  },
  'sunflower-field': {
    label: 'Sunflower field',
    source: SUNFLOWER_FIELD,
    alt: 'A girl with long orange hair holding a book, standing by a path through a sunflower field with a lone tree, at sunset by day and under a crescent moon with fireflies by night',
  },
  datacenter: {
    label: 'Data centre',
    source: DATACENTER,
    alt: 'A girl with long orange hair holding a book, standing in a data centre aisle between black server racks with gold trim, spinning fans and blinking indicator lights',
  },
}
const DEFAULT = 'chibi-library'
const STORE_KEY = 'scene'

// Warm cream by day; a lamp-lit glow by night. Shared by every scene for now.
const { theme, problems } = makeColors({
  label: 'Moe backdrops',
  // no accent: the app's own stays, so the usage bars don't read as a warning at a calm 3 %
  roles: { danger: '#b3392f', success: '#4e7d3a', warning: '#a86f14', pro: '#7a4f94' },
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

const look = (scene: string): ThemeSetArgs => ({
  colors: theme,
  backdrop: { scene, glass: { blur: 18, opacity: 0.72 } },
})

const usage = (current: string) =>
  'Scenes: ' +
  Object.keys(SCENES)
    .map(name => (name === current ? `${name} (current)` : name))
    .join(', ') +
  '. Switch with /moe <scene>.'

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))

    if (unpainted !== undefined) {
      $.ui.toast(unpainted)
    }
    const kept = await $.store.get(STORE_KEY)
    const scene = typeof kept === 'string' && kept in SCENES ? kept : DEFAULT
    const set = await $.theme.set(look(scene))

    if (!set.isDrawn) {
      $.ui.status(set.reason)
    }
    await $.command.register({
      name: 'moe',
      description: 'Switch the moe backdrop scene',
      argumentHint: '[scene]',
    })

    return next(e)
  })

  // A session can start before the desktop or mobile app attaches. The theme
  // still stands and draws once one does, so the "not drawn" line from
  // session.start no longer holds: clear it.
  on('session.attach', ($, e, next) => {
    if (e.surface === 'desktop' || e.surface === 'mobile') {
      $.ui.status(undefined)
    }

    return next(e)
  })

  on('command.run', { command: 'moe' }, async ($, e) => {
    const kept = await $.store.get(STORE_KEY)
    const current = typeof kept === 'string' && kept in SCENES ? kept : DEFAULT
    const wanted = e.args.trim()

    if (wanted === '') {
      return { text: usage(current) }
    }
    if (!(wanted in SCENES)) {
      return { text: `No scene called "${wanted}". ${usage(current)}` }
    }
    const set = await $.theme.set(look(wanted))

    if (!set.isDrawn) {
      return { text: `Could not draw ${wanted}: ${set.reason}` }
    }
    await $.store.set(STORE_KEY, wanted)

    return { text: `Backdrop: ${SCENES[wanted]?.label ?? wanted}. Kept for new sessions too.` }
  })

  // The backdrop draws one root Svg per scene, each kept under the 131,072-character limit.
  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    const scene = SCENES[e.props.scene]

    if ((e.surface !== 'desktop' && e.surface !== 'mobile') || scene === undefined) {
      return next(e)
    }
    const { Svg } = $.ui.resolve(e)

    return <Svg source={scene.source} alt={scene.alt} isInteractive />
  })
}
