USE service_request_db;

-- ============================================
-- 1. INSERT USERS
-- ============================================

INSERT INTO users (name, email, password, role)
SELECT 'Admin User', 'admin@example.com', 'admin123', 'service_coordinator'
WHERE NOT EXISTS (
    SELECT 1 FROM users
    WHERE email = 'admin@example.com'
);

INSERT INTO users (name, email, password, role)
SELECT 'End User', 'end_user@example.com', 'user123', 'customer'
WHERE NOT EXISTS (
    SELECT 1 FROM users
    WHERE email = 'end_user@example.com'
);


-- ============================================
-- 2. INSERT SERVICES
-- ============================================

INSERT INTO services (service_name, category, description, status)
SELECT
    'Laptop Repair',
    'IT Support',
    'Repair and maintenance of laptops and computers',
    'Active'
WHERE NOT EXISTS (
    SELECT 1 FROM services
    WHERE service_name = 'Laptop Repair'
);

INSERT INTO services (service_name, category, description, status)
SELECT
    'Internet Support',
    'Network',
    'Troubleshooting internet and network connectivity issues',
    'Active'
WHERE NOT EXISTS (
    SELECT 1 FROM services
    WHERE service_name = 'Internet Support'
);

INSERT INTO services (service_name, category, description, status)
SELECT
    'Software Installation',
    'Software',
    'Installation and configuration of required software',
    'Active'
WHERE NOT EXISTS (
    SELECT 1 FROM services
    WHERE service_name = 'Software Installation'
);


-- ============================================
-- 3. INSERT SERVICE REQUESTS
-- ============================================

INSERT INTO service_requests
    (user_id, service_id, request_date, status)
SELECT
    u.id,
    s.id,
    '2026-09-19 10:00:00',
    'Pending'
FROM users u
JOIN services s
    ON s.service_name = 'Laptop Repair'
WHERE u.email = 'end_user@example.com'
AND NOT EXISTS (
    SELECT 1
    FROM service_requests sr
    WHERE sr.user_id = u.id
      AND sr.service_id = s.id
      AND sr.request_date = '2026-09-19 10:00:00'
);


INSERT INTO service_requests
    (user_id, service_id, request_date, status)
SELECT
    u.id,
    s.id,
    '2026-09-19 11:00:00',
    'In Progress'
FROM users u
JOIN services s
    ON s.service_name = 'Internet Support'
WHERE u.email = 'end_user@example.com'
AND NOT EXISTS (
    SELECT 1
    FROM service_requests sr
    WHERE sr.user_id = u.id
      AND sr.service_id = s.id
      AND sr.request_date = '2026-09-19 11:00:00'
);


-- ============================================
-- 4. INSERT SERVICE HISTORY
-- ============================================

INSERT INTO service_history
    (user_id, service_id, action_date, status)
SELECT
    u.id,
    s.id,
    '2026-09-19 11:30:00',
    'Request Created'
FROM users u
JOIN services s
    ON s.service_name = 'Laptop Repair'
WHERE u.email = 'end_user@example.com'
AND NOT EXISTS (
    SELECT 1
    FROM service_history sh
    WHERE sh.user_id = u.id
      AND sh.service_id = s.id
      AND sh.action_date = '2026-09-19 11:30:00'
);


INSERT INTO service_history
    (user_id, service_id, action_date, status)
SELECT
    u.id,
    s.id,
    '2026-09-19 12:00:00',
    'Request In Progress'
FROM users u
JOIN services s
    ON s.service_name = 'Internet Support'
WHERE u.email = 'end_user@example.com'
AND NOT EXISTS (
    SELECT 1
    FROM service_history sh
    WHERE sh.user_id = u.id
      AND sh.service_id = s.id
      AND sh.action_date = '2026-09-19 12:00:00'
);