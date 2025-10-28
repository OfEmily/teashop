CREATE TABLE tea
(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	name TEXT NOT NULL,
	composition TEXT NOT NULL
);

INSERT INTO tea
	(name, composition)
VALUES
	('Горный','Зверобой'),
	('Луговой','Чебрец'),
	('Успокаивабщий','Мята')