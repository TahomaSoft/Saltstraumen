


class BluCredDict:
  credentials_dict = {
    'handle': 'static_text',
    'DID': 'static_text',
    'app_pwd': 'semi-static_text',
    'session_token': 'ephemeral',
    'refresh_token': 'ephemeral',
    'session_token_create_time': 'reserved',
    'refresh_token_create_time': 'reserved',
    'session_token_expiration': 'reserved',
    'refresh_token_expiration': 'reserved',

  }


class BluUrlDict:
  bskyURLdict = {
    'Get_DID_from_Handle': 'https://bsky.social/xrpc/com.atproto.identity.resolveHandle',
    'Create_Session': 'https://bsky.social/xrpc/com.atproto.server.createSession',
    'Refresh_Session': 'https://bsky.social/xrpc/com.atproto.server.refreshSession',
    'Blob_Up': 'https://bsky.social/xrpc/com.atproto.repo.uploadBlob',
    'Create_Record': 'https://bsky.social/xrpc/com.atproto.repo.createRecord',
    'Get_Author_Feed': 'https://bsky.social/xrpc/app.bsky.feed.getAuthorFeed',
    'Get_Actor_Feed': 'https://bsky.social/xrpc/app.bsky.feed.getActorFeeds',
    'Get_Home_Timeline': 'https://bsky.social/xrpc/app.bsky.feed.getTimeline'
  }


class BluImgEmb:
  image_embed_dict = {
    "embed": {
      "$type": "app.bsky.embed.images",
      "images" :[]
    }
  }

'''



      "images": [
        {
          "alt": "Photo One",
          "aspectRatio": {
            "height": 'integer',
            "width": 'integer',
          },
          "image": {
            "$type": "blob",
            "ref": {
              "$link": "string"
            },
            "mimeType": "image/jpeg",
            "size": 'integer'
          }
        },
      ]
      
      "labels": {
        "$type": "com.atproto.label.defs#selfLabels",
        "values": [
          {
            "val": "sexual"
          }
        ]
      },
      
    }
  }
  
'''
