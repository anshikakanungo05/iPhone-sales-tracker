from .database import get_connection


# CREATE SALE
def create_sale(sale):
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO iphone_sales
            (customer_name, phone_model, color, storage_gb,
             price, sale_date, store_location)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            RETURNING id, customer_name, phone_model, color,
                      storage_gb, price, sale_date,
                      store_location, created_at;
        """

        values = (
            sale.customer_name,
            sale.phone_model,
            sale.color,
            sale.storage_gb,
            sale.price,
            sale.sale_date,
            sale.store_location
        )

        cursor.execute(query, values)
        result = cursor.fetchone()
        connection.commit()

        return result

    except Exception as e:
        print("CREATE SALE ERROR:", repr(e))

        if connection:
            connection.rollback()

        raise

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# GET ALL SALES
def get_all_sales(phone_model=None):
    connection = get_connection()
    cursor = connection.cursor()

    if phone_model:
        query = """
            SELECT id, customer_name, phone_model, color, storage_gb,
                   price, sale_date, store_location, created_at
            FROM iphone_sales
            WHERE phone_model = %s
            ORDER BY id;
        """

        cursor.execute(query, (phone_model,))

    else:
        query = """
            SELECT id, customer_name, phone_model, color, storage_gb,
                   price, sale_date, store_location, created_at
            FROM iphone_sales
            ORDER BY id;
        """

        cursor.execute(query)

    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results


# GET SALE BY ID
def get_sale_by_id(sale_id):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        SELECT id, customer_name, phone_model, color, storage_gb,
               price, sale_date, store_location, created_at
        FROM iphone_sales
        WHERE id = %s;
    """

    cursor.execute(query, (sale_id,))

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    return result


# UPDATE SALE
def update_sale(sale_id, sale):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        UPDATE iphone_sales
        SET customer_name = %s,
            phone_model = %s,
            color = %s,
            storage_gb = %s,
            price = %s,
            sale_date = %s,
            store_location = %s
        WHERE id = %s
        RETURNING id, customer_name, phone_model, color, storage_gb,
                  price, sale_date, store_location, created_at;
    """

    values = (
        sale.customer_name,
        sale.phone_model,
        sale.color,
        sale.storage_gb,
        sale.price,
        sale.sale_date,
        sale.store_location,
        sale_id
    )

    cursor.execute(query, values)

    result = cursor.fetchone()

    connection.commit()

    cursor.close()
    connection.close()

    return result


# DELETE SALE
def delete_sale(sale_id):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        DELETE FROM iphone_sales
        WHERE id = %s
        RETURNING id;
    """

    cursor.execute(query, (sale_id,))

    result = cursor.fetchone()

    connection.commit()

    cursor.close()
    connection.close()

    return result


# SALES STATISTICS
def get_sales_statistics():
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        SELECT
            COUNT(*) AS total_sales,
            COALESCE(SUM(price), 0) AS total_revenue,
            COALESCE(AVG(price), 0) AS average_sale_price
        FROM iphone_sales;
    """

    cursor.execute(query)

    basic_stats = cursor.fetchone()

    model_query = """
        SELECT phone_model, COUNT(*) AS sales_count
        FROM iphone_sales
        GROUP BY phone_model
        ORDER BY sales_count DESC
        LIMIT 1;
    """

    cursor.execute(model_query)

    popular_model = cursor.fetchone()

    cursor.close()
    connection.close()

    return basic_stats, popular_model