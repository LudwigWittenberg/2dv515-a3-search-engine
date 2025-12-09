import { useState } from 'react'
import { fetcher } from '../lib/fetcher'
import { SearchBar } from './SearchBar'

type Page = {
  title: string
  wordFreq_score: number
  total_score: number
  docLocation_score: number
}

export function Application() {
  const [data, setData] = useState<Page[]>([])
  const onSearch = (query: string) => {
    const URL = `http://localhost:8000/api?search=${query}`

    const getData = async () => {
      const result: Page[] = await fetcher(URL)
      console.log(result)

      setData(result as Page[])
    }
    getData()
  }
  return (
    <div className='home'>
      <SearchBar onSearch={onSearch} />

      <table>
        <thead>
          <tr>
            <th>Title</th>
            <th>Score</th>
            <th>Content</th>
            <th>Location</th>
          </tr>
        </thead>
        <tbody>
          {data &&
            data.map((page, idx) => (
              <tr key={idx}>
                <td>{page.title}</td>
                <td>{page.wordFreq_score.toFixed(2)}</td>
                <td>{page.total_score.toFixed(2)}</td>
                <td>{page.docLocation_score.toFixed(2)}</td>
              </tr>
            ))}
        </tbody>
      </table>
    </div>
  )
}
