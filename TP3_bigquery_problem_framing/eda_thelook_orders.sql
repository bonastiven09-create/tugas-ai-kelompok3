-- TP3 — EDA di BigQuery Public Dataset: bigquery-public-data.thelook_ecommerce.orders
-- Jalankan satu per satu di BigQuery Console. Aktifkan Dry Run dulu untuk estimasi biaya.
-- Catatan: hasil publik dapat berubah seiring pembaruan dataset; catat tanggal eksekusi.

-- Langkah 0: cek skema orders
SELECT column_name, data_type
FROM `bigquery-public-data.thelook_ecommerce`.INFORMATION_SCHEMA.COLUMNS
WHERE table_name = 'orders'
ORDER BY column_name;

-- Langkah 0A: cek skema users untuk join Q8
SELECT column_name, data_type
FROM `bigquery-public-data.thelook_ecommerce`.INFORMATION_SCHEMA.COLUMNS
WHERE table_name = 'users'
ORDER BY column_name;

-- Q1. Profiling dasar: jumlah baris, unik, dan rentang waktu
SELECT
  COUNT(*) AS total_baris,
  COUNT(DISTINCT order_id) AS order_unik,
  COUNT(DISTINCT user_id) AS user_unik,
  MIN(created_at) AS tanggal_awal,
  MAX(created_at) AS tanggal_akhir,
  DATE_DIFF(DATE(MAX(created_at)), DATE(MIN(created_at)), DAY) AS rentang_hari
FROM `bigquery-public-data.thelook_ecommerce.orders`;

-- Q2. Missing rate per kolom status proses
SELECT
  COUNT(*) AS total_baris,
  COUNTIF(returned_at IS NULL) AS null_returned_at,
  ROUND(100 * COUNTIF(returned_at IS NULL) / COUNT(*), 2) AS persen_null_returned_at,
  COUNTIF(shipped_at IS NULL) AS null_shipped_at,
  ROUND(100 * COUNTIF(shipped_at IS NULL) / COUNT(*), 2) AS persen_null_shipped_at,
  COUNTIF(delivered_at IS NULL) AS null_delivered_at,
  ROUND(100 * COUNTIF(delivered_at IS NULL) / COUNT(*), 2) AS persen_null_delivered_at
FROM `bigquery-public-data.thelook_ecommerce.orders`;

-- Q3. Distribusi status pesanan
SELECT
  status,
  COUNT(*) AS jumlah,
  ROUND(100 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS persen
FROM `bigquery-public-data.thelook_ecommerce.orders`
GROUP BY status
ORDER BY jumlah DESC;

-- Q4. Tren jumlah pesanan per bulan
SELECT
  DATE_TRUNC(DATE(created_at), MONTH) AS bulan,
  COUNT(*) AS pesanan,
  COUNT(DISTINCT order_id) AS pesanan_unik
FROM `bigquery-public-data.thelook_ecommerce.orders`
GROUP BY bulan
ORDER BY bulan;

-- Ringkasan Q4: bulan dengan pesanan tertinggi dan terendah
WITH tren AS (
  SELECT
    DATE_TRUNC(DATE(created_at), MONTH) AS bulan,
    COUNT(*) AS pesanan
  FROM `bigquery-public-data.thelook_ecommerce.orders`
  GROUP BY bulan
),
peringkat AS (
  SELECT *,
         RANK() OVER (ORDER BY pesanan DESC) AS rank_tertinggi,
         RANK() OVER (ORDER BY pesanan ASC) AS rank_terendah
  FROM tren
)
SELECT 'tertinggi' AS kategori, bulan, pesanan
FROM peringkat
WHERE rank_tertinggi = 1
UNION ALL
SELECT 'terendah' AS kategori, bulan, pesanan
FROM peringkat
WHERE rank_terendah = 1
ORDER BY kategori, bulan;

-- Q5. Jumlah item per pesanan
SELECT
  num_of_item,
  COUNT(*) AS jumlah_pesanan,
  ROUND(100 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS persen
FROM `bigquery-public-data.thelook_ecommerce.orders`
GROUP BY num_of_item
ORDER BY num_of_item;

-- Q6. Urutan waktu tidak logis
SELECT
  COUNT(*) AS jumlah_janggal,
  ROUND(100 * COUNT(*) / (SELECT COUNT(*) FROM `bigquery-public-data.thelook_ecommerce.orders`), 4) AS persen_janggal
FROM `bigquery-public-data.thelook_ecommerce.orders`
WHERE shipped_at < created_at
   OR delivered_at < shipped_at
   OR returned_at < delivered_at;

-- Q7. Duplikat order_id
SELECT
  COUNT(*) AS total_baris,
  COUNT(DISTINCT order_id) AS order_unik,
  COUNT(*) - COUNT(DISTINCT order_id) AS jumlah_duplikat,
  ROUND(100 * (COUNT(*) - COUNT(DISTINCT order_id)) / COUNT(*), 4) AS persen_duplikat
FROM `bigquery-public-data.thelook_ecommerce.orders`;

-- Q8. Persentase pesanan dikembalikan per negara
SELECT
  u.country,
  COUNT(*) AS total_pesanan,
  COUNTIF(o.status = 'Returned') AS dikembalikan,
  ROUND(100 * COUNTIF(o.status = 'Returned') / COUNT(*), 2) AS persen_return
FROM `bigquery-public-data.thelook_ecommerce.orders` o
JOIN `bigquery-public-data.thelook_ecommerce.users` u
  ON o.user_id = u.id
WHERE u.country IS NOT NULL
GROUP BY u.country
HAVING COUNT(*) >= 500
ORDER BY persen_return DESC
LIMIT 10;

-- Q9. Pemeriksaan nilai pesanan tidak valid dan status asing
SELECT
  COUNTIF(num_of_item IS NULL) AS item_null,
  COUNTIF(num_of_item < 0) AS item_negatif,
  COUNTIF(num_of_item = 0) AS item_nol,
  COUNTIF(status IS NULL) AS status_null,
  COUNT(DISTINCT status) AS jumlah_status_unik
FROM `bigquery-public-data.thelook_ecommerce.orders`;
