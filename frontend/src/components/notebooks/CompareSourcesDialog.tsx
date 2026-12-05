'use client'

import { useState } from 'react'
import { useQueryClient } from '@tanstack/react-query'
import { toast } from 'sonner'

import { Button } from '@/components/ui/button'
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog'
import { Label } from '@/components/ui/label'
import { notebooksApi } from '@/lib/api/notebooks'
import { QUERY_KEYS } from '@/lib/api/query-client'
import { useNotebookSources } from '@/lib/hooks/use-sources'
import { useTranslation } from '@/lib/hooks/use-translation'
import { getApiErrorMessage } from '@/lib/utils/error-handler'

interface CompareSourcesDialogProps {
  open: boolean
  onOpenChange: (open: boolean) => void
  notebookId: string
}

export function CompareSourcesDialog({
  open,
  onOpenChange,
  notebookId,
}: CompareSourcesDialogProps) {
  const { t } = useTranslation()
  const queryClient = useQueryClient()
  const { sources, isLoading } = useNotebookSources(open ? notebookId : '')
  const [sourceA, setSourceA] = useState('')
  const [sourceB, setSourceB] = useState('')
  const [output, setOutput] = useState('')
  const [pending, setPending] = useState(false)

  const close = () => {
    setOutput('')
    onOpenChange(false)
  }

  const onCompare = async () => {
    if (!sourceA || !sourceB || sourceA === sourceB) {
      toast.error(t('notebooks.compareNeedTwo'))
      return
    }
    setPending(true)
    try {
      const result = await notebooksApi.compareSources(notebookId, {
        source_a_id: sourceA,
        source_b_id: sourceB,
      })
      setOutput(result.output)
      await queryClient.invalidateQueries({ queryKey: QUERY_KEYS.notes(notebookId) })
      toast.success(t('notebooks.updateSuccess'))
    } catch (error) {
      toast.error(getApiErrorMessage(error, t))
    } finally {
      setPending(false)
    }
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[560px]">
        <DialogHeader>
          <DialogTitle>{t('notebooks.compareSources')}</DialogTitle>
          <DialogDescription>{t('notebooks.compareSourcesDesc')}</DialogDescription>
        </DialogHeader>
        <div className="space-y-3">
          <div className="space-y-1">
            <Label htmlFor="compare-source-a">{t('navigation.sources')} A</Label>
            <select
              id="compare-source-a"
              className="border-input bg-background h-9 w-full rounded-md border px-2 text-sm"
              value={sourceA}
              onChange={(event) => setSourceA(event.target.value)}
              disabled={isLoading}
            >
              <option value="">—</option>
              {sources.map((source) => (
                <option key={source.id} value={source.id}>
                  {source.title || source.id}
                </option>
              ))}
            </select>
          </div>
          <div className="space-y-1">
            <Label htmlFor="compare-source-b">{t('navigation.sources')} B</Label>
            <select
              id="compare-source-b"
              className="border-input bg-background h-9 w-full rounded-md border px-2 text-sm"
              value={sourceB}
              onChange={(event) => setSourceB(event.target.value)}
              disabled={isLoading}
            >
              <option value="">—</option>
              {sources.map((source) => (
                <option key={source.id} value={source.id}>
                  {source.title || source.id}
                </option>
              ))}
            </select>
          </div>
          {output && (
            <pre className="bg-muted max-h-64 overflow-auto whitespace-pre-wrap rounded-md p-3 text-sm">
              {output}
            </pre>
          )}
        </div>
        <DialogFooter className="gap-2 sm:gap-0">
          <Button type="button" variant="outline" onClick={close}>
            {t('common.cancel')}
          </Button>
          <Button type="button" onClick={onCompare} disabled={pending}>
            {pending ? t('common.creating') : t('notebooks.compareRun')}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  )
}
