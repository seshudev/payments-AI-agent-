import { useEffect, useState } from "react";
import api from "../api/api";

function Dashboard() {

    const [transactions, setTransactions] = useState([]);

    useEffect(() => {

        loadTransactions();

    }, []);

    async function loadTransactions() {

        try {

            const response = await api.get("/transactions");

            setTransactions(response.data);

        } catch (error) {

            console.log(error);

        }

    }

    return (

        <div>

            <h1>Payments AI Dashboard</h1>

            <h3>Total Transactions : {transactions.length}</h3>

        </div>

    );

}

export default Dashboard;