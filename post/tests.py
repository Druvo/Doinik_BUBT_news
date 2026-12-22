from django.test import TestCase
from django.urls import reverse

from post.models import Category, Post


class PostPageTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='CSE')
        self.post = Post.objects.create(
            title='No image story', category=self.category, description='text'
        )

    def test_detail_url(self):
        self.assertEqual(
            reverse('details', args=[self.post.pk]),
            f'/post/details/{self.post.pk}/',
        )

    def test_pages_render_without_image(self):
        for url in (reverse('home'), reverse('details', args=[self.post.pk])):
            self.assertContains(self.client.get(url), 'No image story')

    def test_imageless_post_uses_placeholder(self):
        for url in (reverse('home'), reverse('details', args=[self.post.pk])):
            self.assertContains(self.client.get(url), '/static/images/placeholder.svg')

    def test_department_menu_lists_category_posts(self):
        response = self.client.get(reverse('home'))
        menu = response.content.decode().split('megamenu-tabs-pane', 1)[1]
        self.assertIn('No image story', menu.split('</header>', 1)[0])
