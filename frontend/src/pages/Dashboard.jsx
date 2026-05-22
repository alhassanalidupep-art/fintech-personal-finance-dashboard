import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { dashboardAPI, transactionAPI } from '../services/api';
import './Dashboard.css';

function Dashboard({ user, onLogout }) {
  const [summary, setSummary] = useState(null);
  const [transactions, setTransactions] = useState([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      const summaryResponse = await dashboardAPI.getSummary();
      setSummary(summaryResponse.data);
      
      const transactionsResponse = await transactionAPI.getAll();
      setTransactions(transactionsResponse.data);
    } catch (err) {
      console.error('Error loading dashboard:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    onLogout();
    navigate('/login');
  };

  if (loading) {
    return <div className="loading">Loading...</div>;
  }

  return (
    <div className="dashboard">
      <nav className="navbar">
        <div className="nav-content">
          <h1>💰 Finance Dashboard</h1>
          <div className="nav-right">
            <span>Welcome, {user.username}!</span>
            <button className="btn btn-secondary" onClick={handleLogout}>Logout</button>
          </div>
        </div>
      </nav>

      <div className="container">
        {summary && (
          <div className="summary-cards">
            <div className="summary-card">
              <h3>Total Income</h3>
              <p className="amount income">${summary.total_income.toFixed(2)}</p>
            </div>
            <div className="summary-card">
              <h3>Total Expense</h3>
              <p className="amount expense">${summary.total_expense.toFixed(2)}</p>
            </div>
            <div className="summary-card">
              <h3>Balance</h3>
              <p className="amount">${summary.balance.toFixed(2)}</p>
            </div>
            <div className="summary-card">
              <h3>This Month</h3>
              <p className="amount">${(summary.monthly_income - summary.monthly_expense).toFixed(2)}</p>
            </div>
          </div>
        )}

        <div className="transactions-section">
          <h2>Recent Transactions</h2>
          {transactions.length > 0 ? (
            <table className="transactions-table">
              <thead>
                <tr>
                  <th>Date</th>
                  <th>Category</th>
                  <th>Description</th>
                  <th>Type</th>
                  <th>Amount</th>
                </tr>
              </thead>
              <tbody>
                {transactions.slice(0, 10).map((transaction) => (
                  <tr key={transaction.id}>
                    <td>{new Date(transaction.date).toLocaleDateString()}</td>
                    <td>{transaction.category}</td>
                    <td>{transaction.description}</td>
                    <td>
                      <span className={`badge ${transaction.type}`}>
                        {transaction.type}
                      </span>
                    </td>
                    <td className={transaction.type}>
                      {transaction.type === 'income' ? '+' : '-'}${transaction.amount.toFixed(2)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          ) : (
            <p>No transactions yet. Add one to get started!</p>
          )}
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
