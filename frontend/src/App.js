import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [config, setConfig] = useState({
    name: '',
    email: '',
    phone: '',
    linkedin: '',
    resumePath: '',
    apiKey: ''
  });
  const [jobUrl, setJobUrl] = useState('');
  const [status, setStatus] = useState('');

  useEffect(() => {
    loadConfig();
  }, []);

  const loadConfig = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/config');
      setConfig(response.data);
    } catch (error) {
      console.error('Failed to load config:', error);
    }
  };

  const saveConfig = async () => {
    try {
      await axios.post('http://localhost:5000/api/config', config);
      setStatus('Configuration saved!');
    } catch (error) {
      setStatus('Failed to save configuration');
    }
  };

  const applyToJob = async () => {
    if (!jobUrl) {
      setStatus('Please enter a job URL');
      return;
    }

    try {
      setStatus('Starting application...');
      const response = await axios.post('http://localhost:5000/api/apply', { url: jobUrl });
      setStatus(response.data.message);
    } catch (error) {
      setStatus('Application failed');
    }
  };

  return (
    <div className="App">
      <h1>AI Job Application Bot</h1>
      
      <div className="section">
        <h2>Configuration</h2>
        <input
          type="text"
          placeholder="OpenAI API Key"
          value={config.apiKey}
          onChange={(e) => setConfig({...config, apiKey: e.target.value})}
        />
        <input
          type="text"
          placeholder="Full Name"
          value={config.name}
          onChange={(e) => setConfig({...config, name: e.target.value})}
        />
        <input
          type="email"
          placeholder="Email"
          value={config.email}
          onChange={(e) => setConfig({...config, email: e.target.value})}
        />
        <input
          type="text"
          placeholder="Phone"
          value={config.phone}
          onChange={(e) => setConfig({...config, phone: e.target.value})}
        />
        <input
          type="text"
          placeholder="LinkedIn Profile"
          value={config.linkedin}
          onChange={(e) => setConfig({...config, linkedin: e.target.value})}
        />
        <input
          type="text"
          placeholder="Resume File Path"
          value={config.resumePath}
          onChange={(e) => setConfig({...config, resumePath: e.target.value})}
        />
        <button onClick={saveConfig}>Save Configuration</button>
      </div>

      <div className="section">
        <h2>Apply to Job</h2>
        <input
          type="url"
          placeholder="Job Application URL"
          value={jobUrl}
          onChange={(e) => setJobUrl(e.target.value)}
        />
        <button onClick={applyToJob}>Start Application</button>
      </div>

      {status && <div className="status">{status}</div>}
    </div>
  );
}

export default App;