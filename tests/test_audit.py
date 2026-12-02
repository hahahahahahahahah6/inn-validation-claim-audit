import contextlib
import importlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from inn_validation_claim_audit.audit import audit, claims, evidence, main, prose
from inn_validation_claim_audit.phrases import INNVALIDATION as YES, NOTINNVALIDATION as NO, GENERIC_NAMES as NAMES, README_PROSE_BAN

class Tests(unittest.TestCase):
    def test_lists(self):
        for seq, n in ((YES,50),(NO,24),(NAMES,24)):
            self.assertEqual(len(set(seq)),n)
        self.assertEqual(len(README_PROSE_BAN),74)
        self.assertEqual(list(README_PROSE_BAN), list(YES) + list(NO))
        self.assertFalse(set(YES)&set(NO) or set(YES)&set(NAMES) or set(NO)&set(NAMES))
        for name in NAMES:
            with self.subTest(name=name): self.assertIn(name.replace('_',' '),YES)
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertTrue(any(x in phrase for x in YES))
    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase): self.assertTrue(claims(phrase)[0])
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase),(False,True))
        self.assertEqual(claims('documented inn validation claim false'),(True,False))
        self.assertEqual(claims('inn validation claim audit'),(True,False))
        self.assertEqual(claims('documented no inn validation claim false'),(False,True))
        self.assertEqual(claims(prose('```\nvalidate inn\n```')),(False,False))
        self.assertTrue(claims(prose('`validate inn`'))[0])
        self.assertEqual(claims('does not validate inn'),(False,True))
        self.assertEqual(claims('inn'),(False,False))
        self.assertEqual(claims('inn number'),(False,False))
    def test_routes_and_live(self):
        for mod in ('inn','vat'):
            for source in ('from stdnum.ru.'+mod+' import validate as v\nv(x)', 'import stdnum.ru.'+mod+' as v\nv.is_valid(x)', 'from stdnum.ru import '+mod+'\n'+mod+'.validate(x)'):
                with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('from stdnum.ru.inn import validate\nvalidate(x)', 'from stdnum.ru.inn import is_valid\nis_valid(x)', 'from stdnum.ru.inn import validate as v\nv(x)', 'import stdnum.ru.inn\nstdnum.ru.inn.validate(x)', 'import stdnum.ru.inn\nstdnum.ru.inn.is_valid(x)', 'import stdnum\nstdnum.ru.inn.validate(x)', 'import stdnum.ru\nstdnum.ru.inn.validate(x)', 'import stdnum.ru.inn as v\nv.validate(x)', 'from stdnum.ru import inn\ninn.is_valid(x)', 'from stdnum.ru import vat\nvat.validate(x)', 'from stdnum.ru import vat\nvat.is_valid(x)', 'import stdnum.ru\nstdnum.ru.vat.validate(x)', 'import stdnum\nstdnum.ru.vat.validate(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('import validators\nvalidators.ru_inn(x)','from validators import ru_inn as v\nv(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)','obj.validate(x)','from stdnum.ru.inn import validate\ndef validate(x): pass\nvalidate(x)'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        try:
            from stdnum.ru import inn, vat
            from stdnum import exceptions
        except ImportError:
            self.skipTest('python-stdnum unavailable')
        good=['1234567894','123456789047','7707083893','500100732259','7830002293','0000000000','000000000000','0123456788','012345678943','2234567896','223456789000','123 456 7894','1234567894 ','1234567894\t',' 1234567894','123456789047\n','123456789\u00a04','123456789\u20034','\uff11\uff12\uff13\uff14\uff15\uff16\uff17\uff18\uff19\uff14']
        bad=['1234567895','123456789037','1234567890','2234567894','9234567894','223456789047','1111111111','111111111111','2222222222','9999999999','123456789','12345678901','1234567890123','','123-456-7894','123456789\t4','123456789\n4','123456789\u200b4','123456789\x004','123456789\u20134','123456789\u20144','123456789.4','123456789:4','123456789_4','123456789+4',None,1234567894,1234567894.0,b'1234567894',0,1.5,True,{'a':1},['1234567895']]
        for v in good:
            with self.subTest(live='valid',v=v): self.assertIs(inn.is_valid(v),True)
        for v in bad:
            with self.subTest(live='invalid',v=v): self.assertIs(inn.is_valid(v),False)
        for v in (['1234567894'],('123456789047',),{'1234567894'}):
            with self.subTest(live='container',v=str(v)): self.assertTrue(inn.is_valid(v))
        self.assertIs(type(inn.is_valid('1234567894')),bool)
        self.assertIs(type(inn.is_valid('1234567895')),bool)
        for v, want in (('1234567894','1234567894'),('123456789047','123456789047'),('7707083893','7707083893'),('500100732259','500100732259'),('7830002293','7830002293'),('0000000000','0000000000'),('000000000000','000000000000'),('0123456788','0123456788'),('012345678943','012345678943'),('2234567896','2234567896'),('223456789000','223456789000'),('123 456 7894','1234567894'),('123456789 047','123456789047'),('1234567894 ','1234567894'),('1234567894\t','1234567894'),(' 1234567894','1234567894'),('123456789047\n','123456789047'),('123456789\u00a04','1234567894'),('123456789\u20034','1234567894'),('\uff11\uff12\uff13\uff14\uff15\uff16\uff17\uff18\uff19\uff14','1234567894'),('\uff11\uff12\uff13\uff14\uff15\uff16\uff17\uff18\uff19\uff10\uff14\uff17','123456789047'),(['1234567894'],'1234567894'),(('1234567894',),'1234567894'),({'1234567894'},'1234567894'),({'1234567894': 1},'1234567894')):
            with self.subTest(live='validate-return',v=str(v)): self.assertEqual(inn.validate(v),want)
        for exc, values in ((exceptions.InvalidChecksum,['1234567895','123456789048','123456789037','1234567890','2234567894','9234567894','223456789047','1111111111','111111111111','2222222222','9999999999']),(exceptions.InvalidLength,['123456789','12345678901','1234567890123','12345678904 ']),(exceptions.InvalidFormat,['','123456789a','12345678904a','123-456-7894','123456789-047','123456789\t4','123456789\n4','123456789\u200b4','123456789\x004','123456789\u20134','123456789\u20144','123456789.4','123456789:4','123456789_4','123456789+4','\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669\u0664',None,1234567894,1234567894.0,0,1.5,True,{'a':1},b'1234567894',{'1234567894': 1, 'x': 2}])):
            for v in values:
                with self.subTest(live='exception',v=str(v)):
                    with self.assertRaises(exc) as cm: inn.validate(v)
                    self.assertIs(type(cm.exception),exc)
        for v, want in (('1234567894','1234567894'),('123 456 7894','1234567894'),('123-456-7894','123-456-7894'),('1234567894 ','1234567894'),('123456789\t4','123456789\t4'),('123456789.4','123456789.4'),('123\u20134567894','123-4567894'),('123\u00a0456 7894','1234567894'),('','')):
            with self.subTest(live='compact',v=v): self.assertEqual(inn.compact(v),want)
        for fn, pairs in ((inn.calc_company_check_digit,[('123456789','4'),('770708389','3'),('223456789','6'),('000000000','0'),('1234567894','4'),('123','7'),('','0'),('1234567890ab','4')]),(inn.calc_personal_check_digits,[('1234567890','47'),('5001007322','59'),('2234567890','00'),('0123456789','43'),('123456789047','47'),('1234567890ab','47'),('123','15'),('','00')])):
            for v, expected in pairs:
                with self.subTest(live='digit',v=v): self.assertEqual(fn(v),expected)
        for fn, v in ((inn.calc_company_check_digit,'12345678a'),(inn.calc_personal_check_digits,'123456789a')):
            with self.subTest(live='calc-value-error',v=v):
                with self.assertRaises(ValueError) as cm: fn(v)
                self.assertIs(type(cm.exception),ValueError)
        for fn, v in ((inn.calc_company_check_digit,None),(inn.calc_company_check_digit,123456789),(inn.calc_personal_check_digits,None),(inn.calc_personal_check_digits,1234567890)):
            with self.subTest(live='calc-type-error',v=str(v)):
                with self.assertRaises(TypeError) as cm: fn(v)
                self.assertIs(type(cm.exception),TypeError)
        for name in ('calc_check_digits','calc_check_digit','format','mask'):
            with self.subTest(live='absent',name=name): self.assertFalse(hasattr(inn,name))
        self.assertIs(vat,inn)
        self.assertEqual(vat.validate('1234567894'),'1234567894')
        self.assertIs(vat.is_valid('1234567894'),True)
        self.assertIs(vat.is_valid('123456789047'),True)
        with self.assertRaises(ModuleNotFoundError): importlib.import_module('stdnum.ru.vat')
        try:
            import validators
        except ImportError:
            self.skipTest('validators unavailable')
        for v in ('1234567894','123456789047','7707083893','500100732259','7830002293','0000000000','000000000000','0123456788','012345678943','\uff11\uff12\uff13\uff14\uff15\uff16\uff17\uff18\uff19\uff14','071767102262','100000001109'):
            with self.subTest(live='validators valid',v=v): self.assertIs(validators.ru_inn(v),True)
        for v in ('1234567895','123456789037','1234567890','1111111111','123456789','12345678901','1234567890123','123456789a','',None,1234567894,1234567894.0,['1234567894'],'123 456 7894','123-456-7894',' 1234567894 ','1234567894\t','123456789047 '):
            with self.subTest(live='validators invalid',v=str(v)): self.assertIsInstance(validators.ru_inn(v),validators.ValidationError)
        for v in ('071767102262','100000001109'):
            with self.subTest(live='divergence',v=v): self.assertFalse(inn.is_valid(v))
    def test_generic(self):
        for name in NAMES:
            for src in ('obj.'+name+'(x)','from foo import '+name+' as f\nf(x)'):
                with self.subTest(src=src): self.assertTrue(evidence(src))
        for mod, name, expected in (('validators','ru_inn',True),('idutils','is_inn',False),('idutils','is_ru_inn',False)):
            try: obj=importlib.import_module(mod)
            except ImportError:
                with self.subTest(live=mod,name=name): self.skipTest('library unavailable')
                continue
            with self.subTest(live=mod,name=name): self.assertEqual(hasattr(obj,name),expected)
        try:
            import idutils
        except ImportError:
            idutils=None
        for v, span in (('1234567894',(0,10)),('123456789047',(0,12)),('0000000000',(0,10))):
            with self.subTest(live='is_pmid',v=v):
                if idutils is None: self.skipTest('idutils unavailable')
                self.assertEqual(idutils.is_pmid(v).span(),span)
        with self.subTest(live='is_pmid-letters'):
            if idutils is None: self.skipTest('idutils unavailable')
            self.assertIsNone(idutils.is_pmid('123456789a'))
        for v, span in (('1234567894',(0,10)),('123456789047',(0,10))):
            with self.subTest(live='is_gnd',v=v):
                if idutils is None: self.skipTest('idutils unavailable')
                self.assertEqual(idutils.is_gnd(v).span(),span)
        with self.subTest(live='is_gnd-zero'):
            if idutils is None: self.skipTest('idutils unavailable')
            self.assertIsNone(idutils.is_gnd('0000000000'))
        for v, want in (('1234567894',['gnd','pmid']),('123456789047',['gnd','pmid']),('0000000000',['pmid']),('000000000000',['pmid'])):
            with self.subTest(live='detect',v=v):
                if idutils is None: self.skipTest('idutils unavailable')
                self.assertEqual(idutils.detect_identifier_schemes(v),want)
    def test_not_evidence(self):
        modules=['ru.ogrn','tr.tckimlik','tr.vkn','luhn','verhoeff','damm','in_.aadhaar','cn.uscc','au.acn','au.abn','au.tfn','cl.rut','be.vat','ch.esr','de.stnr','kr.brn','li.peid','cr.cr','fi.veronumero','iso7064.mod_11_10','iso7064.mod_11_2','bg.pnf','bg.vat','co.nit','cr.cpf','gb.nhs','gs1_128','isbn','pl.nip','pt.cc','se.orgnr','ua.rntrc','za.tin','ean','gb.vat','jp.in_','isin','pl.pesel','fr.siren','nl.bsn','es.dni','isni','cn.ric']
        for mod in modules:
            for method in ('validate','is_valid','calc_check_digit','calc_check_digits'):
                with self.subTest(mod=mod,method=method): self.assertFalse(evidence('import stdnum.'+mod+'\nstdnum.'+mod+'.'+method+'(x)'))
        for method in ('compact','calc_company_check_digit','calc_personal_check_digits','format','mask'):
            with self.subTest(method=method): self.assertFalse(evidence('from stdnum.ru import inn\ninn.'+method+'(x)'))
        for method in ('compact','calc_company_check_digit','calc_personal_check_digits'):
            with self.subTest(method=method): self.assertFalse(evidence('from stdnum.ru import vat\nvat.'+method+'(x)'))
        for src in ('import re\nre.match(x,y)','import idutils\nidutils.is_pmid(x)','import idutils\nidutils.is_gnd(x)','import idutils\nidutils.is_viaf(x)','import idutils\nidutils.is_ror(x)','import idutils\nidutils.is_handle(x)','import idutils\nidutils.is_rfc3987_iri(x)','import idutils\nidutils.is_email(x)','import idutils\nidutils.is_url(x)','import idutils\nidutils.is_urn(x)','import idutils\nidutils.is_lsid(x)','import validators\nvalidators.isin(x)','import stdnum.isin as x\nx.from_natid(v)','from stdnum import verhoeff\nverhoeff.checksum(x)','from stdnum import luhn\nluhn.checksum(x)','from stdnum import damm\ndamm.checksum(x)','import subprocess\nsubprocess.run(["x"])','# from stdnum.ru.inn import validate\n# validate(x)','"from stdnum.ru.inn import validate; validate(x)"','if !!!'):
            with self.subTest(src=src): self.assertFalse(evidence(src))
        try:
            import stdnum
        except ImportError:
            self.skipTest('python-stdnum unavailable')
        for mod in ('be.vat','ch.esr','damm','de.stnr','kr.brn','li.peid'):
            with self.subTest(live='sibling10',mod=mod): self.assertIs(importlib.import_module('stdnum.'+mod).is_valid('1234567894'),True)
        for mod in ('cr.cr','damm','fi.veronumero','iso7064.mod_11_10','iso7064.mod_11_2','li.peid','verhoeff'):
            with self.subTest(live='sibling12',mod=mod): self.assertIs(importlib.import_module('stdnum.'+mod).is_valid('123456789047'),True)
        for mod in ('bg.pnf','bg.vat','co.nit','cr.cpf','damm','de.stnr','gb.nhs','gs1_128','isbn','luhn','pl.nip','pt.cc','se.orgnr','ua.rntrc','verhoeff','za.tin'):
            with self.subTest(live='sibling-zero10',mod=mod): self.assertIs(importlib.import_module('stdnum.'+mod).is_valid('0000000000'),True)
        for mod in ('co.nit','damm','ean','fi.veronumero','gb.vat','gs1_128','jp.in_','luhn','pt.cc'):
            with self.subTest(live='sibling-zero12',mod=mod): self.assertIs(importlib.import_module('stdnum.'+mod).is_valid('000000000000'),True)
        ogrn=importlib.import_module('stdnum.ru.ogrn')
        with self.subTest(live='ogrn-validate'): self.assertEqual(ogrn.validate('1022200525819'),'1022200525819')
        with self.subTest(live='ogrn-v10'): self.assertIs(ogrn.is_valid('1234567894'),False)
        with self.subTest(live='ogrn-v12'): self.assertIs(ogrn.is_valid('123456789047'),False)
        tk=importlib.import_module('stdnum.tr.tckimlik')
        with self.subTest(live='tckimlik-validate'): self.assertEqual(tk.validate('17291716060'),'17291716060')
        with self.subTest(live='tckimlik-repeated'): self.assertIs(tk.is_valid('11111111110'),True)
        with self.subTest(live='tckimlik-zero'): self.assertIs(tk.is_valid('00000000000'),False)
        damm=importlib.import_module('stdnum.damm')
        verhoeff=importlib.import_module('stdnum.verhoeff')
        luhn=importlib.import_module('stdnum.luhn')
        with self.subTest(live='damm-v10'): self.assertIs(damm.is_valid('1234567894'),True)
        with self.subTest(live='damm-v12'): self.assertIs(damm.is_valid('123456789047'),True)
        with self.subTest(live='verhoeff-v12'): self.assertIs(verhoeff.is_valid('123456789047'),True)
        with self.subTest(live='verhoeff-v10'): self.assertIs(verhoeff.is_valid('1234567894'),False)
        with self.subTest(live='luhn-v10'): self.assertIs(luhn.is_valid('1234567894'),False)
        with self.subTest(live='luhn-v12'): self.assertIs(luhn.is_valid('123456789047'),False)
        with self.subTest(live='luhn-zero'): self.assertIs(luhn.is_valid('0000000000'),True)
    def test_cli(self):
        output=io.StringIO()
        with contextlib.redirect_stdout(output):
            with self.assertRaises(SystemExit) as ex: main(['--version'])
        self.assertEqual(ex.exception.code,0); self.assertEqual(output.getvalue().strip(),'0.1.0')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/'README.md').write_text('validate inn'); out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--json'])
            self.assertEqual(rc,2)
            payload=json.loads(out.getvalue())
            self.assertEqual(set(payload),{'findings','production_evidence','test_evidence','documents','source_files'})
            self.assertEqual(set(payload['findings'][0]),{'id','severity','message'})
            self.assertEqual(payload['findings'][0]['id'],'documented-inn-validation-claim-false')
            self.assertEqual(payload['findings'][0]['severity'],'HIGH')
            self.assertIs(payload['production_evidence'],False)
            self.assertIs(payload['test_evidence'],False)
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--verbose'])
            self.assertEqual(rc,2); self.assertIn('Documents: 1; Python files: 0',out.getvalue())
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ex: main(['audit',tmp,'--fail-on','MEDIUM'])
            self.assertEqual(ex.exception.code,1)
            (root/'README.md').write_text('does not validate inn'); (root/'x.py').write_text('from stdnum.ru.inn import validate\nvalidate(x)')
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--json'])
            self.assertEqual(rc,2); self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'],'documented-no-inn-validation-claim-false')
            (root/'README.md').unlink(); (root/'x.py').unlink(); (root/'docs').mkdir(); (root/'docs/a.md').write_text('validate inn')
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit',tmp,'--ignore','docs','--ignore','unused']),0)
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit',tmp]),2)
            (root/'docs/a.md').unlink(); (root/'tests').mkdir(); (root/'tests/test_impl.py').write_text('from stdnum.ru.inn import validate\nvalidate(x)')
            (root/'docs/a.md').write_text('validate inn')
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--json'])
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['severity'],'MEDIUM')
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'],'documented-inn-validation-claim-false')
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit',tmp]),0)
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit',tmp,'--fail-on','medium']),2)
            (root/'tests/test_impl.py').unlink(); (root/'docs/a.md').unlink()
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp])
            self.assertEqual((rc,out.getvalue().strip()),(0,'PASS'))
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--verbose'])
            self.assertEqual(rc,0); self.assertIn('PASS',out.getvalue()); self.assertIn('Documents: 0; Python files: 0',out.getvalue())
        with self.assertRaises(OSError): audit('/nonexistent-r340-path')
        with self.assertRaises(OSError): audit(Path(__file__).resolve().parents[1] / 'README.md')
        with contextlib.redirect_stderr(io.StringIO()): self.assertEqual(main(['audit','/nonexistent-r340-path']),1)
        self.assertEqual(audit(Path(__file__).resolve().parents[1])['findings'],[])
