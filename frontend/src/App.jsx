import {useEffect,useState} from "react";
import {getTransactions} from "./api";
import "./App.css";
import {
  FaMoneyBillWave,
  FaCheckCircle,
  FaTimesCircle,
  FaShieldAlt,
} from "react-icons/fa";

function App() {
  const [transactions,setTransactions]=useState([]);


useEffect(()=>{

getTransactions()
.then(data=>{
 console.log(data);
 setTransactions(data);
})

},[]);
  return (
    <div className="dashboard">

      {/* Header */}

      <header className="header">
        <h1>Payments AI Operations Dashboard</h1>

        <div className="user">
          Welcome, Operations Analyst
        </div>
      </header>

      {/* KPI Cards */}

      <div className="cards">

        <div className="card">
          <FaMoneyBillWave size={35}/>
          <h2>1250</h2>
          <p>Total Payments</p>
        </div>

        <div className="card success">
          <FaCheckCircle size={35}/>
          <h2>1185</h2>
          <p>Successful</p>
        </div>

        <div className="card failed">
          <FaTimesCircle size={35}/>
          <h2>52</h2>
          <p>Failed</p>
        </div>

        <div className="card fraud">
          <FaShieldAlt size={35}/>
          <h2>13</h2>
          <p>Fraud Alerts</p>
        </div>

      </div>

      {/* Main Content */}

      <div className="content">

        {/* Transactions */}

        <div className="transactions">

          <h2>Recent Transactions</h2>

          <table>

            <thead>

              <tr>
                <th>ID</th>
                <th>Customer</th>
                <th>Amount</th>
                <th>Status</th>
              </tr>

            </thead>

            <tbody>

              {
              transactions.map((transaction)=>(

            <tr key={transaction.id}>

            <td>{transaction.id}</td>

            <td>{transaction.customer_name}</td>

            <td>
            $/{transaction.amount}
            </td>

            <td>
            {transaction.status}
            </td>

            </tr>

              ))
              }

            </tbody>

          </table>

        </div>

        {/* AI Panel */}

        <div className="ai-panel">

          <h2>AI Analysis</h2>

          <div className="analysis">

            <p>

              Select a transaction and click
              <strong> Analyze </strong>
              to receive AI-powered payment insights.

            </p>

          </div>

        </div>

      </div>

    </div>
  );
}

export default App;