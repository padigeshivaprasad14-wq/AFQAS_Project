CREATE DATABASE IF NOT EXISTS afqas_db CHARACTER SET utf8mb4;
USE afqas_db;
CREATE TABLE IF NOT EXISTS farmers (
 id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL,
 email VARCHAR(150) UNIQUE NOT NULL, password_hash VARCHAR(255) NOT NULL,
 phone VARCHAR(20), location VARCHAR(120), preferred_language VARCHAR(30) DEFAULT 'English',
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS queries (
 id INT AUTO_INCREMENT PRIMARY KEY, farmer_id INT NOT NULL, question TEXT NOT NULL,
 intent VARCHAR(60), answer TEXT NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY (farmer_id) REFERENCES farmers(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS disease_advisories (
 id INT AUTO_INCREMENT PRIMARY KEY, crop_name VARCHAR(80), disease_name VARCHAR(100),
 symptoms TEXT, recommended_action TEXT
);
INSERT INTO disease_advisories(crop_name,disease_name,symptoms,recommended_action)
SELECT 'Tomato','Early blight (example)','Brown leaf lesions may occur.',
'Example reference only. Confirm diagnosis and treatment with a local agricultural expert.'
WHERE NOT EXISTS (SELECT 1 FROM disease_advisories WHERE crop_name='Tomato');
