export type NotebookMode = 'general' | 'legal' | 'finance'

export function normalizeMode(mode?: string | null): NotebookMode {
  if (mode === 'legal' || mode === 'finance') return mode
  return 'general'
}

export function modeLabelKey(
  mode?: string | null,
): 'notebooks.modeGeneral' | 'notebooks.modeLegal' | 'notebooks.modeFinance' {
  const normalized = normalizeMode(mode)
  if (normalized === 'legal') return 'notebooks.modeLegal'
  if (normalized === 'finance') return 'notebooks.modeFinance'
  return 'notebooks.modeGeneral'
}

/** General transformations are always shown. A specialized row needs a matching notebook. */
export function transformationVisibleForModes(
  transformationMode: string | null | undefined,
  notebookModes: string[],
): boolean {
  if (notebookModes.length === 0) return true
  const mode = normalizeMode(transformationMode)
  if (mode === 'general') return true
  return notebookModes.some((notebookMode) => normalizeMode(notebookMode) === mode)
}
