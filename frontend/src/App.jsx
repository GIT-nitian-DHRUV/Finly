import "./App.css";

function App() {
  return (
    <div className="app">
      <nav className="navbar">
        <h2>Finly<span>.</span></h2>
        <span>Investor Intelligence Platform</span>
      </nav>

      <main className="hero">
        <p className="tagline">AI-POWERED FINANCIAL INTELLIGENCE</p>

        <h1>
          Understand financial data.
          <br />
          <span>Invest with intelligence.</span>
        </h1>

        <p className="description">
          Analyze financial reports, extract meaningful insights
          and interact with your financial documents using AI.
        </p>

        <div className="status">
          <span className="dot"></span>
          Finly development environment initialized
        </div>
      </main>
    </div>
  );
}

export default App;
