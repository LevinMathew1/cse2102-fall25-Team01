import { describe, it, expect, vi, beforeEach } from 'vitest'

async function fetchListings() {
  const res = await fetch('http://localhost:5001/api/listings')
  if (!res.ok) throw new Error('Failed to fetch')
  return res.json()
}

describe('fetchListings()', () => {
  beforeEach(() => vi.restoreAllMocks())

  it('returns parsed listings on success', async () => {
    vi.spyOn(global, 'fetch').mockResolvedValue({
      ok: true,
      json: async () => [{ id: '1', title: 'Desk', price: 60 }]
    })
    const data = await fetchListings()
    expect(data[0].title).toBe('Desk')
  })

  it('throws error when fetch fails', async () => {
    vi.spyOn(global, 'fetch').mockResolvedValue({ ok: false })
    await expect(fetchListings()).rejects.toThrow('Failed to fetch')
  })
})
