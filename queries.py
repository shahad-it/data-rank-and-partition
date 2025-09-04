# pylint:disable=C0111,C0103

def order_rank_per_customer(db):
    pass  # YOUR CODE HERE
    query = """
    SELECT
        OrderID,
        CustomerID,
        OrderDate,
        RANK() OVER (
            PARTITION BY CustomerID
            ORDER BY OrderDate
        ) AS OrderRank
    FROM Orders
    ORDER BY CustomerID, OrderDate;
    """
    return db.execute(query).fetchall()

def order_cumulative_amount_per_customer(db):
    pass  # YOUR CODE HERE
    query = """
    WITH OrderTotals AS (
        SELECT 
            OrderID,
            SUM(UnitPrice * Quantity) AS OrderTotal
        FROM OrderDetails
        GROUP BY OrderID
    )
    SELECT
        o.OrderID,
        o.CustomerID,
        o.OrderDate,
        SUM(ot.OrderTotal) OVER (
            PARTITION BY o.CustomerID
            ORDER BY o.OrderDate
        ) AS OrderCumulativeAmount
    FROM Orders o
    JOIN OrderTotals ot ON o.OrderID = ot.OrderID
    ORDER BY o.CustomerID, o.OrderDate;
    """
    return db.execute(query).fetchall()
