import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'
import ExportPlanner from './pages/ExportPlanner.jsx'
import CopilotPage from './pages/CopilotPage.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <ExportPlanner />
    <CopilotPage/>
  </StrictMode>,
)
