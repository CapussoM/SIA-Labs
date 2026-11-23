"""Test di base per analytics.py (unittest, nessuna dipendenza esterna).

Esegui dalla radice del progetto:
    python3 -m unittest discover -s tests -v
"""
import unittest

from analytics import calculate_album_stats, calculate_average_tracks


class TestAverageTracks(unittest.TestCase):
    def test_media_di_tre_album(self):
        albums = [{'track_count': 10}, {'track_count': 12}, {'track_count': 8}]
        self.assertEqual(calculate_average_tracks(albums), 10)

    def test_album_senza_track_count_vale_zero(self):
        albums = [{'track_count': 10}, {}]
        self.assertEqual(calculate_average_tracks(albums), 5)


class TestAlbumStats(unittest.TestCase):
    def _album(self, album_id, tracks, popularity):
        return {'album_id': album_id, 'title': f'Album {album_id}',
                'track_count': tracks, 'popularity': popularity}

    def test_esclude_album_con_poche_tracce(self):
        stats = calculate_album_stats([self._album(1, 5, 50), self._album(2, 6, 50)])
        self.assertEqual([s['album_id'] for s in stats], [2])

    def test_tier_platinum_sopra_80(self):
        stats = calculate_album_stats([self._album(1, 10, 70)])
        self.assertEqual(stats[0]['tier'], 'platinum')  # 70 * 1.2 = 84

    def test_massimo_cinque_ordinati(self):
        albums = [self._album(i, 10, i * 10) for i in range(1, 8)]
        stats = calculate_album_stats(albums)
        self.assertEqual(len(stats), 5)
        self.assertEqual(stats[0]['album_id'], 7)


if __name__ == '__main__':
    unittest.main()
