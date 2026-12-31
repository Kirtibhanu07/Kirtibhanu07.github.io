"""Extract the two original UCI sheets. Use the second sheet for Dec 2010 onward."""
import sys, zipfile, re, csv
from xml.etree import ElementTree as ET
with zipfile.ZipFile(sys.argv[1]) as z, open('lines.csv','w') as out:
    strings=[''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    w=csv.writer(out)
    w.writerow(['invoice','qty','date','price','buyer'])
    for i in (1,2):
        raw=z.read(f'xl/worksheets/sheet{i}.xml')
        for row in re.finditer(rb'<row .*?</row>',raw):
            cells={k:strings[int(v)] if b't="s"' in a else v.decode() for k,a,v in re.findall(rb'<c r="([ADEFG])\d+"([^>]*)><v>([^<]+)</v>',row.group())}
            if len(cells)<5 or cells[b'A']=='Invoice': continue
            if (float(cells[b'E'])<40513)==(i==1):
                w.writerow([cells[k] for k in (b'A',b'D',b'E',b'F',b'G')])
        del raw
