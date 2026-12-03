"""Release selection for catalogs that support ZIP packages."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import struct
import sys
import unittest
from unittest.mock import patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import update_catalogs as catalog


class ZipReleaseTest(unittest.TestCase):
    def setUp(self):
        image = bytearray(4096)
        struct.pack_into('<I', image, 4, 128)
        image[16:20] = b'NRO0'
        image[128:132] = b'MOD0'
        struct.pack_into('<4sII', image, 156, b'OUN0', 2, 1)
        self.nro = bytes(image)
        buf = BytesIO()
        with ZipFile(buf, 'w') as archive:
            archive.writestr('switch/demo/demo.nro', self.nro)
            archive.writestr('switch/demo/assets/info.txt', b'hello')
        self.contents = {'demo.nro': self.nro, 'bundle.zip': buf.getvalue()}
        self.base = 'https://github.com/test/demo/releases/download/'
        self.previous = catalog.Build(('app','demo','nro','1','Demo','Publisher','Tools','Example.'),
                                      '', ('file\t4096\t'+'0'*64+'\tlauncher.nro',),
                                      self.base+'v1/demo.nro')

    def metadata(self, name):
        data = self.contents[name]
        return dict(name=name, size=len(data), digest='sha256:'+sha256(data).hexdigest(),
                    state='uploaded', browser_download_url=self.base+'v2/'+name)

    def update(self, names, previous=None, modern=True):
        catalog.find_update.cache_clear()
        fetched = []
        def request(req, timeout):
            name = req.full_url.rsplit('/',1)[1]
            fetched.append(name)
            return BytesIO(self.contents[name])
        release = dict(tag_name='v2', assets=[self.metadata(name) for name in names])
        with patch.object(catalog, 'latest_release', return_value=release), patch.object(catalog,'urlopen',request):
            result = catalog.find_update(previous or self.previous, modern)
        return result, fetched

    def test_release_selection(self):
        zipped, downloaded = self.update(['bundle.zip'])
        self.assertEqual(downloaded,['bundle.zip'])
        self.assertEqual(zipped.app[2:4],('nro-zip','2'))
        self.assertEqual(zipped.files[0],f'file\t4096\t{sha256(self.nro).hexdigest()}\tlauncher.nro')
        self.assertTrue(zipped.files[1].endswith('\tswitch/demo/demo.nro'))
        for order in (['bundle.zip','demo.nro'], ['demo.nro','bundle.zip']):
            raw, downloaded = self.update(order,zipped)
            self.assertEqual((raw.app[2],downloaded),('nro',['demo.nro']))
            self.assertEqual(len(raw.files),1)
        unchanged, downloaded = self.update(['bundle.zip'], modern=False)
        self.assertEqual((unchanged,downloaded),(self.previous,[]))

    def test_bad_or_ambiguous_standalone(self):
        self.contents['extra.nro'] = self.nro
        self.contents['other.nro'] = self.nro
        result, downloaded = self.update(['bundle.zip','extra.nro','other.nro'])
        self.assertEqual((result,downloaded),(self.previous,[]))
        self.contents['demo.nro'] = bytes(4096)
        result, downloaded = self.update(['bundle.zip','demo.nro'])
        self.assertEqual((result,downloaded),(self.previous,['demo.nro']))

    def test_switch_one_binary_does_not_hide_gmca_switch_two_zip(self):
        self.base = 'https://github.com/thcolin/gamepad-media-center-aggregator/releases/download/'
        self.previous = catalog.Build(self.previous.app, '', self.previous.files, self.base+'v1/demo.nro')
        self.contents['GMCA.nro'] = bytes(4096)
        self.contents['GMCA-switch2.nro.zip'] = self.contents['bundle.zip']
        zipped, downloaded = self.update(['GMCA.nro','GMCA-switch2.nro.zip'])
        self.assertEqual((zipped.app[2], downloaded), ('nro-zip', ['GMCA-switch2.nro.zip']))
        self.contents['GMCA-switch2.nro'] = self.nro
        direct, downloaded = self.update(['GMCA.nro','GMCA-switch2.nro.zip','GMCA-switch2.nro'], zipped)
        self.assertEqual((direct.app[2], downloaded), ('nro', ['GMCA-switch2.nro']))

    def test_missing_animated_edition_keeps_verified_build(self):
        app = ('app', 'pkforge-animated', *self.previous.app[2:])
        previous = catalog.Build(app, '', self.previous.files, self.base+'v1/PKForge-AIO-Animated.nro')
        self.contents['PKForge-2D.nro'] = self.nro
        result, downloaded = self.update(['PKForge-2D.nro'], previous)
        self.assertEqual((result, downloaded), (previous, []))

    def test_rolling_zip_uses_asset_upload_date(self):
        previous = catalog.Build(self.previous.app, '', self.previous.files, self.base+'latest/demo.nro')
        asset = self.metadata('bundle.zip')
        asset.update(browser_download_url=self.base+'latest/bundle.zip', updated_at='2026-11-21T20:34:45Z')
        release = dict(tag_name='latest', assets=[asset])
        with patch.object(catalog, 'latest_release', return_value=release), patch.object(
                catalog, 'urlopen', return_value=BytesIO(self.contents['bundle.zip'])):
            result = catalog.find_update(previous, True)
        self.assertEqual(result.app[2:4], ('nro-zip', '2026.11.21.203445'))

    def test_exact_limit(self):
        raw = self.metadata('demo.nro')
        raw['size'] = 512*1024*1024
        self.assertEqual(catalog.release_asset(raw,'test/demo','v2',catalog.ZIP_FEED_LIMIT).size,raw['size'])
        with self.assertRaises(catalog.IncompatibleRelease):
            catalog.release_asset(raw,'test/demo','v2')
        raw['size'] += 1
        with self.assertRaises(catalog.IncompatibleRelease):
            catalog.release_asset(raw,'test/demo','v2',catalog.ZIP_FEED_LIMIT)


if __name__ == '__main__':
    unittest.main()
