import React from 'react'
import { describe, it, expect, vi, beforeEach } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'

function Listings() {
  const [data, setData] = React.useState([])
  const [error, setError] = React.useState(null)
  const [loading, setLoading] = React.useState(true)

  React.useEffect(() => {
    fetch('/api/listings')
      .then(r => r.ok ? r.json() : Promise.reject('Failed'))
      .then(setData)
      .catch(setError)
      .finally(() => setLoading(false))
  }, [])

  if (loading) return <p role="status">Loading...</p>
  if (error) return <p role="alert">Error: {error}</p>
  return (
    <ul>
      {data.map(i => (
        <li key={i.id} aria-label="listing">{i.title} - ${i.price}</li>
      ))}
    </ul>
  )
}

describe('Listings', () => {
  beforeEach(() => vi.restoreAllMocks())

  it('renders fetched listings', async () => {
    vi.spyOn(global, 'fetch').mockResolvedValue({
      ok: true,
      json: async () => [{ id: '1', title: 'Desk', price: 60 }]
    })
    render(<Listings />)
    expect(screen.getByRole('status')).toHaveTextContent('Loading')
    await waitFor(() => {
      expect(screen.getByText(/Desk - \$60/)).toBeInTheDocument()
    })
  })

  it('shows error message when fetch fails', async () => {
    vi.spyOn(global, 'fetch').mockResolvedValue({ ok: false })
    render(<Listings />)
    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent('Error')
    })
  })
})
