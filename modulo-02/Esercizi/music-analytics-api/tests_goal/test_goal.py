"""Test che falliscono di proposito: traguardo per l'esercizio 12_Goal_Loop/goal_test.md.

Non modificare questo file durante l'esercizio: va cambiato il codice, non i test.
Esegui dalla radice del progetto:
    python3 -m unittest discover -s tests_goal -v
"""
import unittest

from analytics import calculate_album_stats, calculate_average_tracks
from models import MusicStore


def _album(album_id, tracks, popularity):
    return {'album_id': album_id, 'title': f'Album {album_id}',
            'track_count': tracks, 'popularity': popularity}


class TestTraguardo(unittest.TestCase):
    def test_media_con_lista_vuota_vale_zero(self):
        self.assertEqual(calculate_average_tracks([]), 0)

    def test_media_non_cambia_con_album_normali(self):
        self.assertEqual(calculate_average_tracks([{'track_count': 10}, {'track_count': 11}]), 10.5)

    def test_artist_exists(self):
        store = MusicStore()
        self.assertTrue(store.artist_exists(1))
        self.assertFalse(store.artist_exists(99))

    def test_album_stats_accetta_top_n(self):
        albums = [_album(i, 10, i * 10) for i in range(1, 8)]
        self.assertEqual(len(calculate_album_stats(albums, top_n=3)), 3)
        self.assertEqual(len(calculate_album_stats(albums)), 5)

    def test_album_di_un_artista_in_ordine_di_titolo(self):
        titoli = [a.title for a in MusicStore().get_albums_by_artist(5)]
        self.assertEqual(titoli, ['Dirt', 'Facelift'])


if __name__ == '__main__':
    unittest.main()
