month = int(input('Syötä haalutun kuukauden järjestysnumero: '))


seasons = ('talvi', 'talvi', 'kevät', 'kevät', 'kevät', 'kesä', 'kesä', 'kesä', 'syksy', 'syksy' , 'syksy' ,'talvi')
month_order = seasons[month-1]
print(f'Halutun kuukaudenn vuodenaika on: {month_order}')




"""
Kirjoita ohjelma, joka kysyy käyttäjältä kuukauden numeron, 
jonka jälkeen ohjelma tulostaa sitä vastaavan vuodenajan (kevät, kesä, syksy, talvi). 
Tallenna ohjelmassasi kuukausia vastaavat vuodenajat merkkijonoina monikkotietorakenteeseen. 
Määritellään kukin vuodenaika kolmen kuukauden mittaiseksi siten, että joulukuu on ensimmäinen talvikuukausi.
"""