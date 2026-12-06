import hw4
import unittest

class hw4tests(unittest.TestCase):

  def setUp(self):
    hw4.current_list = [county.county for county in hw4.data]


  def test_whitespace(self):
    self.assertEqual(hw4.processor("filter-gt:Education.Bachelor's Degree or Higher:60"), ["filter-gt", "Education.Bachelor's Degree or Higher", "60"])
  def test_display(self):
    hw4.display()
    self.assertEqual(hw4.current_list, hw4.current_list)


  def test_filter_state_CA(self):
    hw4.filter_state("CA")
    self.assertEqual(len(hw4.current_list), 58)
  def test_filter_state_HI(self):
    hw4.filter_state("HI")
    self.assertEqual(len(hw4.current_list), 5)

  
  def test_filter_gt1(self):
    hw4.filter_gt("Education.Bachelor's Degree or Higher", 50)
    self.assertEqual(len(hw4.current_list), 28)
  def test_filter_gt2(self):
    hw4.filter_gt("Ethnicities.American Indian and Alaska Native Alone", 50)
    self.assertEqual(len(hw4.current_list), 27)


  def test_filter_lt1(self):
    hw4.filter_lt("Income.Persons Below Poverty Level", 25)
    self.assertEqual(len(hw4.current_list), 2812)
  def test_filter_lt2(self):
    hw4.filter_lt("Ethnicities.Two or More Races", 1)
    self.assertEqual(len(hw4.current_list), 364)


  def test_population_total1(self):
    hw4.filter_gt("Education.Bachelor's Degree or Higher", 50)
    self.assertEqual(hw4.population_total(), 24336677)
  def test_population_total2(self):
    hw4.filter_gt("Ethnicities.American Indian and Alaska Native Alone", 50)
    self.assertEqual(hw4.population_total(), 2515379)


  def test_population_field1(self):
    hw4.filter_state("CA")
    self.assertAlmostEqual(hw4.population_field("Ethnicities.Asian Alone"), 6066806, delta=1)
  def test_population_field2(self):
    hw4.filter_state("CA")
    self.assertAlmostEqual(hw4.population_field("Income.Persons Below Poverty Level"), 7355561, delta=1)


  def test_percent_field1(self):
    hw4.filter_state("CA")
    self.assertAlmostEqual(hw4.percent_field("Ethnicities.Asian Alone"), 13, delta=1)
  def test_percent_field2(self):
    hw4.filter_state("CA")
    self.assertAlmostEqual(hw4.percent_field("Income.Persons Below Poverty Level"), 16, delta=1)

if __name__ == '__main__':
  unittest.main()