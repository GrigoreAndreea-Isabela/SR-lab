# Descrierea setului de date

### Nume: Amazon_BestSelling_Books_500.csv
### Kaggle link: https://www.kaggle.com/datasets/shambhurajejagadale/amazon-bestselling-books-dataset-500-books
### Descriere
Setul contine informatii despre 500 de carti bestseller din platforma Amazon si este realizat relativ recent (acum 5 luni). 
Printre atribute se numara: Titlul cartii (string), Autorul (string), Categoria (string), Pretul (double),
Rating-ul (double), Anul Publicarii (int) si numarul de saptamani pentru care cartea a fost considerata bestseller (int).

Am ales acest set de date deoarece il consider potrivit pentru analiza factorilor care caracterizeaza cartile de succes.
Putem vedea, de exemplu, daca exista o legatura intre rating, pret si perioada in care o carte a ramas bestseller 
sau daca anumite categorii de carti sunt mai reprezentate in topul bestsellerelor.
Aceste informatii pot fi folosite ulterior pentru identificarea unor tipare, dar si pentru formularea unor recomandari de carti.

### OUTPUT - Laborator 6

S-au incarcat 500 item_id-uri unice din 'Amazon_BestSelling_Books_500.csv'.
Se trimit 153 interactiuni AddDetailView in Recombee...
S-a trimis un lot de 100 interactiuni...
S-a trimis ultimul lot de interactiuni.
Toate interactiunile AddDetailView au fost trimise cu succes!

Se cer 5 recomandari pentru utilizatorul 'demo_user'...
Recomandari pentru 'demo_user':
  1. itemId=168 | proprietati={'Author': 'Emily St. John Mandel', 'Category': 'Fiction', 'Price': 9.14, 'Title': 'The Beast and Snow'}
  2. itemId=328 | proprietati={'Author': 'Daniel Pink', 'Category': 'Non-Fiction', 'Price': 11.01, 'Title': 'House Reckoning'}
  3. itemId=157 | proprietati={'Author': 'Jonathan Haidt', 'Category': 'Non-Fiction', 'Price': 18.21, 'Title': 'Storm of Ice'}
  4. itemId=358 | proprietati={'Author': 'Emily St. John Mandel', 'Category': 'Fiction', 'Price': 13.6, 'Title': 'A Ice'}
  5. itemId=410 | proprietati={'Author': 'Daniel Kahneman', 'Category': 'Non-Fiction', 'Price': 10.18, 'Title': 'Silver Book'}