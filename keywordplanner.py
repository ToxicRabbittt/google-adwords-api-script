from googleads import adwords

PAGE_SIZE = 100

def main(client):
  # Initialize appropriate service.
    targeting_idea_service = client.GetService(
      'TargetingIdeaService', version='v201806')


    selector = {
    'ideaType': 'KEYWORD',
    'requestType': 'STATS'
    }

    selector['requestedAttributeTypes'] = ['KEYWORD_TEXT', 'SEARCH_VOLUME','TARGETED_MONTHLY_SEARCHES']

    offset = 0
    selector['paging'] = {
    'startIndex': str(offset),
    'numberResults': str(PAGE_SIZE)
    }

    selector['searchParameters'] = [{
    'xsi_type': 'RelatedToQuerySearchParameter',
    'queries': ['Tom Cruise']
    }]

    selector['searchParameters'].append({
    'xsi_type': 'NetworkSearchParameter',
    'networkSetting': {
        'targetGoogleSearch': True,
        'targetSearchNetwork': False,
        'targetContentNetwork': False,
        'targetPartnerSearchNetwork': False
    }
    })
    
    selector['searchParameters'].append({
    'xsi_type': 'LocationSearchParameter',
    'locations': {
        'id': 2356,
    }
    })

    
    page = targeting_idea_service.get(selector)

    for result in page['entries']:
      attributes = {}
      for attribute in result['data']:
        attributes[attribute['key']] = getattr(attribute['value'], 'value', '0')
        print ('Keyword with "%s" ' % (attributes))


if __name__ == '__main__':
  # Initialize client object.
  adwords_client = adwords.AdWordsClient.LoadFromStorage()

  main(adwords_client)
