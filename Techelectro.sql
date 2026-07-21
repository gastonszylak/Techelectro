SELECT * FROM techelectro.ventas;
SELECT * FROM Ventas LIMIT 10;
SELECT
SUM(Precio_Unitario*Cantidad) AS Ingreos_Totales_USD
FROM Ventas
