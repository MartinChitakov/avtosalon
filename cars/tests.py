from django.test import TestCase

from .models import Brand, Car


class SiteTests(TestCase):
    fixtures = ['cars.json']
    data = {'brand': 1, 'model_name': 'Тест', 'year': 2020, 'price': '9999.50'}

    def test_pages_open(self):
        for url in ['/', '/car/1/', '/brand/1/', '/brands/', '/add/',
                    '/car/1/edit/', '/car/1/delete/']:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, url)
            self.assertTemplateUsed(response, 'base.html')

    def test_missing_records_return_404(self):
        for url in ['/car/999/', '/brand/999/', '/car/999/edit/', '/car/999/delete/']:
            self.assertEqual(self.client.get(url).status_code, 404, url)

    def test_search(self):
        response = self.client.get('/', {'q': 'golf'})
        self.assertEqual([c.model_name for c in response.context['cars']], ['Golf'])
        self.assertContains(self.client.get('/', {'q': 'xyz'}), 'Няма намерени автомобили')

    def test_brand_filter_and_count(self):
        response = self.client.get('/brand/1/')
        self.assertEqual({c.model_name for c in response.context['cars']}, {'A4', 'Q5'})
        counts = {b.name: b.car_count for b in self.client.get('/brands/').context['brands']}
        self.assertEqual(counts['Audi'], 2)
        self.assertEqual(len(counts), Brand.objects.count())

    def test_add(self):
        response = self.client.post('/add/', self.data)
        self.assertRedirects(response, f'/car/{Car.objects.get(model_name="Тест").id}/')

    def test_invalid_form_is_not_saved(self):
        response = self.client.post('/add/', {**self.data, 'price': '-1'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Car.objects.count(), 10)

    def test_edit(self):
        self.assertRedirects(self.client.post('/car/1/edit/', self.data), '/car/1/')
        self.assertEqual(Car.objects.get(id=1).model_name, 'Тест')

    def test_delete_only_by_post(self):
        self.client.get('/car/1/delete/')
        self.assertTrue(Car.objects.filter(id=1).exists())
        self.assertRedirects(self.client.post('/car/1/delete/'), '/')
        self.assertFalse(Car.objects.filter(id=1).exists())
