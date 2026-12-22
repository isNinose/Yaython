# coding: utf-8

# flake8: noqa

"""
    Yay! API

    No description provided

    Schema version: 4.26.5
    Code generated; DO NOT EDIT

    Do not edit the class manually.
"""  # noqa: E501


__version__ = "0.0.1"

# import apis into sdk package
from yaython.API.activities_api import ActivitiesApi
from yaython.API.apps_api import AppsApi
from yaython.API.auth_api import AuthApi
from yaython.API.buckets_api import BucketsApi
from yaython.API.calls_api import CallsApi
from yaython.API.chat_rooms_api import ChatRoomsApi
from yaython.API.conversations_api import ConversationsApi
from yaython.API.email_verification_urls_api import EmailVerificationUrlsApi
from yaython.API.games_api import GamesApi
from yaython.API.genres_api import GenresApi
from yaython.API.gifts_api import GiftsApi
from yaython.API.group_mute_api import GroupMuteApi
from yaython.API.groups_api import GroupsApi
from yaython.API.hidden_api import HiddenApi
from yaython.API.moderation_api import ModerationApi
from yaython.API.notification_settings_api import NotificationSettingsApi
from yaython.API.pinned_api import PinnedApi
from yaython.API.posts_api import PostsApi
from yaython.API.received_gifts_api import ReceivedGiftsApi
from yaython.API.sticker_packs_api import StickerPacksApi
from yaython.API.surveys_api import SurveysApi
from yaython.API.threads_api import ThreadsApi
from yaython.API.users_api import UsersApi

# import ApiClient
from yaython.API.api_response import ApiResponse
from yaython.API.api_client import ApiClient
from yaython.configuration import Configuration
from yaython.exceptions import OpenApiException
from yaython.exceptions import ApiTypeError
from yaython.exceptions import ApiValueError
from yaython.exceptions import ApiKeyError
from yaython.exceptions import ApiAttributeError
from yaython.exceptions import ApiException

# import models into sdk package
from yaython.models.active_followings_response import ActiveFollowingsResponse
from yaython.models.activities_response import ActivitiesResponse
from yaython.models.activity import Activity
from yaython.models.activity_score import ActivityScore
from yaython.models.addition_gas_percent_dto import AdditionGasPercentDTO
from yaython.models.additional_setting import AdditionalSetting
from yaython.models.additional_settings_response import AdditionalSettingsResponse
from yaython.models.api_b import ApiB
from yaython.models.api_n import ApiN
from yaython.models.app_review_status_response import AppReviewStatusResponse
from yaython.models.application import Application
from yaython.models.application_config_response import ApplicationConfigResponse
from yaython.models.asset_info import AssetInfo
from yaython.models.asset_info_dto import AssetInfoDTO
from yaython.models.asset_type import AssetType
from yaython.models.attribute import Attribute
from yaython.models.avatar_frame_purchase_detail_dto import AvatarFramePurchaseDetailDTO
from yaython.models.bc_network_data import BCNetworkData
from yaython.models.bag_dto import BagDTO
from yaython.models.bag_response import BagResponse
from yaython.models.balance import Balance
from yaython.models.ban_word import BanWord
from yaython.models.ban_word_type import BanWordType
from yaython.models.ban_words_response import BanWordsResponse
from yaython.models.bgm import Bgm
from yaython.models.bgms_response import BgmsResponse
from yaython.models.blockchain_dto import BlockchainDTO
from yaython.models.blockchain_network_info_response import BlockchainNetworkInfoResponse
from yaython.models.blocked_user_ids_response import BlockedUserIdsResponse
from yaython.models.blocked_users_response import BlockedUsersResponse
from yaython.models.bookmark_post_response import BookmarkPostResponse
from yaython.models.breakdown import Breakdown
from yaython.models.bridge_dto import BridgeDTO
from yaython.models.bump_params import BumpParams
from yaython.models.call_action_signature_response import CallActionSignatureResponse
from yaython.models.call_finished_data import CallFinishedData
from yaython.models.call_gift_history_response import CallGiftHistoryResponse
from yaython.models.call_message import CallMessage
from yaython.models.call_status_response import CallStatusResponse
from yaython.models.call_type import CallType
from yaython.models.callback import Callback
from yaython.models.campaign_dto import CampaignDTO
from yaython.models.campaign_invited_users_response import CampaignInvitedUsersResponse
from yaython.models.campaign_missions_response import CampaignMissionsResponse
from yaython.models.campaign_point_history_dto import CampaignPointHistoryDTO
from yaython.models.campaign_point_history_response import CampaignPointHistoryResponse
from yaython.models.campaign_ranking_response import CampaignRankingResponse
from yaython.models.campaign_response import CampaignResponse
from yaython.models.campaign_vip_empl_bonus_dto import CampaignVipEmplBonusDTO
from yaython.models.campaign_vip_empl_bonus_response import CampaignVipEmplBonusResponse
from yaython.models.campaigns_response import CampaignsResponse
from yaython.models.channel_command import ChannelCommand
from yaython.models.channel_message import ChannelMessage
from yaython.models.channel_typed_message import ChannelTypedMessage
from yaython.models.chat_deleted_data import ChatDeletedData
from yaython.models.chat_invitation import ChatInvitation
from yaython.models.chat_room import ChatRoom
from yaython.models.chat_room_draft import ChatRoomDraft
from yaython.models.chat_room_last_message import ChatRoomLastMessage
from yaython.models.chat_room_response import ChatRoomResponse
from yaython.models.chat_rooms_response import ChatRoomsResponse
from yaython.models.choice import Choice
from yaython.models.code_response import CodeResponse
from yaython.models.coin_amount import CoinAmount
from yaython.models.coin_expiration import CoinExpiration
from yaython.models.common_error_response import CommonErrorResponse
from yaython.models.common_ids_request import CommonIdsRequest
from yaython.models.common_url_response import CommonUrlResponse
from yaython.models.conference_call import ConferenceCall
from yaython.models.conference_call_bump_params import ConferenceCallBumpParams
from yaython.models.conference_call_response import ConferenceCallResponse
from yaython.models.conference_call_user_role import ConferenceCallUserRole
from yaython.models.config import Config
from yaython.models.contact import Contact
from yaython.models.contact_status import ContactStatus
from yaython.models.contact_status_response import ContactStatusResponse
from yaython.models.cooldown import Cooldown
from yaython.models.create_chat_room_response import CreateChatRoomResponse
from yaython.models.create_friend_ships_response import CreateFriendShipsResponse
from yaython.models.create_group_quota import CreateGroupQuota
from yaython.models.create_group_response import CreateGroupResponse
from yaython.models.create_group_thread_request import CreateGroupThreadRequest
from yaython.models.create_mute_keyword_response import CreateMuteKeywordResponse
from yaython.models.create_post_response import CreatePostResponse
from yaython.models.create_quota_response import CreateQuotaResponse
from yaython.models.create_user_response import CreateUserResponse
from yaython.models.d_app_dto import DAppDTO
from yaython.models.d_apps_info_dto import DAppsInfoDTO
from yaython.models.daily_quest import DailyQuest
from yaython.models.dead import Dead
from yaython.models.decoration_frame_dto import DecorationFrameDTO
from yaython.models.default_settings_response import DefaultSettingsResponse
from yaython.models.deposit import Deposit
from yaython.models.details import Details
from yaython.models.details_dto import DetailsDTO
from yaython.models.dot_money_url_response import DotMoneyUrlResponse
from yaython.models.empl_activity_dto import EmplActivityDTO
from yaython.models.empl_activity_detail_response import EmplActivityDetailResponse
from yaython.models.empl_activity_response import EmplActivityResponse
from yaython.models.empl_dto import EmplDTO
from yaython.models.empl_details import EmplDetails
from yaython.models.empl_expiring_list_response import EmplExpiringListResponse
from yaython.models.empl_expiring_response import EmplExpiringResponse
from yaython.models.empl_fee import EmplFee
from yaython.models.empl_fee_response import EmplFeeResponse
from yaython.models.empl_token_exchange_details import EmplTokenExchangeDetails
from yaython.models.empl_transaction import EmplTransaction
from yaython.models.error import Error
from yaython.models.error_type import ErrorType
from yaython.models.ethers_error import EthersError
from yaython.models.event_message import EventMessage
from yaython.models.evolution import Evolution
from yaython.models.expired_empl import ExpiredEmpl
from yaython.models.expired_empl_response import ExpiredEmplResponse
from yaython.models.external_wallet import ExternalWallet
from yaython.models.features_dto import FeaturesDTO
from yaython.models.features_pal_dto import FeaturesPalDTO
from yaython.models.features_result_response import FeaturesResultResponse
from yaython.models.firebase_experiment import FirebaseExperiment
from yaython.models.follow_request_count_response import FollowRequestCountResponse
from yaython.models.follow_users_response import FollowUsersResponse
from yaython.models.footprint_dto import FootprintDTO
from yaython.models.footprints_response import FootprintsResponse
from yaython.models.free_pal_response import FreePalResponse
from yaython.models.friend_ids_response import FriendIdsResponse
from yaython.models.friend_ships_response import FriendShipsResponse
from yaython.models.game import Game
from yaython.models.games_response import GamesResponse
from yaython.models.gender import Gender
from yaython.models.generation import Generation
from yaython.models.genre import Genre
from yaython.models.genres_response import GenresResponse
from yaython.models.gif_image import GifImage
from yaython.models.gif_image_category import GifImageCategory
from yaython.models.gifs_data_response import GifsDataResponse
from yaython.models.gift import Gift
from yaython.models.gift_card_activity_details import GiftCardActivityDetails
from yaython.models.gift_card_option import GiftCardOption
from yaython.models.gift_count import GiftCount
from yaython.models.gift_exchange_histories_response import GiftExchangeHistoriesResponse
from yaython.models.gift_exchange_history import GiftExchangeHistory
from yaython.models.gift_history import GiftHistory
from yaython.models.gift_received_response import GiftReceivedResponse
from yaython.models.gift_received_transaction_response import GiftReceivedTransactionResponse
from yaython.models.gift_reward import GiftReward
from yaython.models.gift_reward_gift import GiftRewardGift
from yaython.models.gift_reward_response import GiftRewardResponse
from yaython.models.gift_rewards import GiftRewards
from yaython.models.gift_senders_response import GiftSendersResponse
from yaython.models.gift_slug_item import GiftSlugItem
from yaython.models.gift_transaction import GiftTransaction
from yaython.models.gift_transaction_detail import GiftTransactionDetail
from yaython.models.gift_transactions_response import GiftTransactionsResponse
from yaython.models.gifting_abilities_response import GiftingAbilitiesResponse
from yaython.models.gifting_ability import GiftingAbility
from yaython.models.gifts_response import GiftsResponse
from yaython.models.group import Group
from yaython.models.group_categories_response import GroupCategoriesResponse
from yaython.models.group_category import GroupCategory
from yaython.models.group_community_campaign_response import GroupCommunityCampaignResponse
from yaython.models.group_gift_history import GroupGiftHistory
from yaython.models.group_gift_history_response import GroupGiftHistoryResponse
from yaython.models.group_in_circle_ranking import GroupInCircleRanking
from yaython.models.group_in_circle_user_leaderboard_response import GroupInCircleUserLeaderboardResponse
from yaython.models.group_leaderboard import GroupLeaderboard
from yaython.models.group_mute_users_response import GroupMuteUsersResponse
from yaython.models.group_notification_settings_response import GroupNotificationSettingsResponse
from yaython.models.group_overall_leaderboard import GroupOverallLeaderboard
from yaython.models.group_overall_leaderboard_response import GroupOverallLeaderboardResponse
from yaython.models.group_ranking import GroupRanking
from yaython.models.group_response import GroupResponse
from yaython.models.group_role import GroupRole
from yaython.models.group_thread_list_response import GroupThreadListResponse
from yaython.models.group_updated_data import GroupUpdatedData
from yaython.models.group_user import GroupUser
from yaython.models.group_user_response import GroupUserResponse
from yaython.models.group_users_response import GroupUsersResponse
from yaython.models.groups_related_response import GroupsRelatedResponse
from yaython.models.groups_response import GroupsResponse
from yaython.models.growth_book_experiment import GrowthBookExperiment
from yaython.models.hatch import Hatch
from yaython.models.hatch_gacha import HatchGacha
from yaython.models.hidden_recommended_post import HiddenRecommendedPost
from yaython.models.hidden_response import HiddenResponse
from yaython.models.hima_users_response import HimaUsersResponse
from yaython.models.id_checker_presigned_url_response import IdCheckerPresignedUrlResponse
from yaython.models.in_app_purchase_product import InAppPurchaseProduct
from yaython.models.in_app_purchase_products_response import InAppPurchaseProductsResponse
from yaython.models.infura_request import InfuraRequest
from yaython.models.infura_response import InfuraResponse
from yaython.models.interest import Interest
from yaython.models.invitation_code import InvitationCode
from yaython.models.invitation_code_response import InvitationCodeResponse
from yaython.models.invited_user_dto import InvitedUserDTO
from yaython.models.invited_user_details_dto import InvitedUserDetailsDTO
from yaython.models.item import Item
from yaython.models.js_event import JSEvent
from yaython.models.joinable_by import JoinableBy
from yaython.models.last_status_screen_user_rank import LastStatusScreenUserRank
from yaython.models.level_up import LevelUp
from yaython.models.level_up_details import LevelUpDetails
from yaython.models.level_up_details_pal import LevelUpDetailsPal
from yaython.models.like_posts_response import LikePostsResponse
from yaython.models.link import Link
from yaython.models.localized_string_dto import LocalizedStringDTO
from yaython.models.log import Log
from yaython.models.login_email_user_request import LoginEmailUserRequest
from yaython.models.login_sns_user_request import LoginSnsUserRequest
from yaython.models.login_update_response import LoginUpdateResponse
from yaython.models.login_user_response import LoginUserResponse
from yaython.models.max_attribute import MaxAttribute
from yaython.models.message import Message
from yaython.models.message_response import MessageResponse
from yaython.models.message_tag import MessageTag
from yaython.models.message_tag_type import MessageTagType
from yaython.models.message_type import MessageType
from yaython.models.messages_response import MessagesResponse
from yaython.models.metadata import Metadata
from yaython.models.mission import Mission
from yaython.models.mission_action_x import MissionActionX
from yaython.models.mission_dto import MissionDTO
from yaython.models.mission_detail_dto import MissionDetailDTO
from yaython.models.mission_item import MissionItem
from yaython.models.mission_section import MissionSection
from yaython.models.mission_section_header import MissionSectionHeader
from yaython.models.mission_type import MissionType
from yaython.models.mission_type_x import MissionTypeX
from yaython.models.model_activity import ModelActivity
from yaython.models.model_coin_amount import ModelCoinAmount
from yaython.models.model_coin_expiration import ModelCoinExpiration
from yaython.models.model_conference_call_user_role import ModelConferenceCallUserRole
from yaython.models.model_create_group_quota import ModelCreateGroupQuota
from yaython.models.model_gift_history import ModelGiftHistory
from yaython.models.model_group import ModelGroup
from yaython.models.model_in_app_purchase_product import ModelInAppPurchaseProduct
from yaython.models.model_interest import ModelInterest
from yaython.models.model_message_tag import ModelMessageTag
from yaython.models.model_post import ModelPost
from yaython.models.model_post_tag import ModelPostTag
from yaython.models.model_product_quota import ModelProductQuota
from yaython.models.model_recent_search import ModelRecentSearch
from yaython.models.model_review import ModelReview
from yaython.models.model_shareable import ModelShareable
from yaython.models.model_shared_url import ModelSharedUrl
from yaython.models.model_sns_info import ModelSnsInfo
from yaython.models.model_survey import ModelSurvey
from yaython.models.model_thread_info import ModelThreadInfo
from yaython.models.model_user_rank import ModelUserRank
from yaython.models.model_video import ModelVideo
from yaython.models.model_walkthrough import ModelWalkthrough
from yaython.models.model_web3_wallet_external_wallet import ModelWeb3WalletExternalWallet
from yaython.models.model_web3_wallet_gas_percent import ModelWeb3WalletGasPercent
from yaython.models.model_web3_wallet_pre_sign import ModelWeb3WalletPreSign
from yaython.models.model_web3_wallet_transaction_history import ModelWeb3WalletTransactionHistory
from yaython.models.multiplier import Multiplier
from yaython.models.multiplier_breakdown import MultiplierBreakdown
from yaython.models.mute_keyword import MuteKeyword
from yaython.models.mute_keyword_request import MuteKeywordRequest
from yaython.models.mute_keyword_response import MuteKeywordResponse
from yaython.models.nft_attribute_dto import NFTAttributeDTO
from yaython.models.nft_metadata_dto import NFTMetadataDTO
from yaython.models.navigation import Navigation
from yaython.models.network import Network
from yaython.models.nft_collection_dto import NftCollectionDTO
from yaython.models.nft_internal_list import NftInternalList
from yaython.models.noreply_mode import NoreplyMode
from yaython.models.notification_setting_response import NotificationSettingResponse
from yaython.models.on_chain_transaction_dto import OnChainTransactionDTO
from yaython.models.on_chain_transactions_response import OnChainTransactionsResponse
from yaython.models.online_status import OnlineStatus
from yaython.models.online_status_enum import OnlineStatusEnum
from yaython.models.page import Page
from yaython.models.pal import Pal
from yaython.models.pal_activity_log import PalActivityLog
from yaython.models.pal_activity_log_details import PalActivityLogDetails
from yaython.models.pal_activity_logs import PalActivityLogs
from yaython.models.pal_dto import PalDTO
from yaython.models.pal_details_dto import PalDetailsDTO
from yaython.models.pal_details_response import PalDetailsResponse
from yaython.models.pal_free_pool_status import PalFreePoolStatus
from yaython.models.pal_free_pool_status_response import PalFreePoolStatusResponse
from yaython.models.pal_gacha import PalGacha
from yaython.models.pal_gacha_availability_response import PalGachaAvailabilityResponse
from yaython.models.pal_gacha_history_response import PalGachaHistoryResponse
from yaython.models.pal_gacha_history_response_item import PalGachaHistoryResponseItem
from yaython.models.pal_gacha_list_response import PalGachaListResponse
from yaython.models.pal_grade import PalGrade
from yaython.models.pal_level_up_response import PalLevelUpResponse
from yaython.models.pal_list_response import PalListResponse
from yaython.models.pal_race_available_pal_list_response import PalRaceAvailablePalListResponse
from yaython.models.pal_race_details_response import PalRaceDetailsResponse
from yaython.models.pal_race_item_dto import PalRaceItemDTO
from yaython.models.pal_race_league_dto import PalRaceLeagueDTO
from yaython.models.pal_race_leagues_response import PalRaceLeaguesResponse
from yaython.models.pal_race_register_response import PalRaceRegisterResponse
from yaython.models.pal_races_response import PalRacesResponse
from yaython.models.pal_rank import PalRank
from yaython.models.pal_response import PalResponse
from yaython.models.parent_message import ParentMessage
from yaython.models.pending_empl_activity import PendingEmplActivity
from yaython.models.pending_empl_activity_details import PendingEmplActivityDetails
from yaython.models.platform_details import PlatformDetails
from yaython.models.policy_agreements_response import PolicyAgreementsResponse
from yaython.models.popular_word import PopularWord
from yaython.models.popular_word_type import PopularWordType
from yaython.models.popular_words_response import PopularWordsResponse
from yaython.models.post import Post
from yaython.models.post_content_state import PostContentState
from yaython.models.post_gift import PostGift
from yaython.models.post_gift_card_exchange import PostGiftCardExchange
from yaython.models.post_likers_response import PostLikersResponse
from yaython.models.post_response import PostResponse
from yaython.models.post_search_filter import PostSearchFilter
from yaython.models.post_search_query import PostSearchQuery
from yaython.models.post_search_scope import PostSearchScope
from yaython.models.post_tag import PostTag
from yaython.models.post_tags_response import PostTagsResponse
from yaython.models.post_transaction import PostTransaction
from yaython.models.post_type import PostType
from yaython.models.posts_response import PostsResponse
from yaython.models.pre_sign import PreSign
from yaython.models.pre_sign_approve import PreSignApprove
from yaython.models.presigned_url import PresignedUrl
from yaython.models.presigned_url_response import PresignedUrlResponse
from yaython.models.presigned_urls_response import PresignedUrlsResponse
from yaython.models.price_dto import PriceDTO
from yaython.models.product_quota import ProductQuota
from yaython.models.profile_image import ProfileImage
from yaython.models.profile_image_dto import ProfileImageDTO
from yaython.models.progress_dto import ProgressDTO
from yaython.models.promotion import Promotion
from yaython.models.promotions_response import PromotionsResponse
from yaython.models.purchase_gift_request import PurchaseGiftRequest
from yaython.models.qualification import Qualification
from yaython.models.race_history import RaceHistory
from yaython.models.race_reward import RaceReward
from yaython.models.read_attachment_request import ReadAttachmentRequest
from yaython.models.realm_chat_room import RealmChatRoom
from yaython.models.realm_conference_call import RealmConferenceCall
from yaython.models.realm_game import RealmGame
from yaython.models.realm_genre import RealmGenre
from yaython.models.realm_gift import RealmGift
from yaython.models.realm_gifting_ability import RealmGiftingAbility
from yaython.models.realm_message import RealmMessage
from yaython.models.realm_platform_details import RealmPlatformDetails
from yaython.models.realm_user import RealmUser
from yaython.models.received_gift import ReceivedGift
from yaython.models.recent_search import RecentSearch
from yaython.models.recent_search_type import RecentSearchType
from yaython.models.recent_searches_response import RecentSearchesResponse
from yaython.models.refresh_counter_request import RefreshCounterRequest
from yaython.models.refresh_counter_requests_response import RefreshCounterRequestsResponse
from yaython.models.register_device_token_response import RegisterDeviceTokenResponse
from yaython.models.register_request import RegisterRequest
from yaython.models.relationship import Relationship
from yaython.models.request import Request
from yaython.models.request_method import RequestMethod
from yaython.models.requirement import Requirement
from yaython.models.result import Result
from yaython.models.review import Review
from yaython.models.review_restriction import ReviewRestriction
from yaython.models.reviews_response import ReviewsResponse
from yaython.models.reward import Reward
from yaython.models.role import Role
from yaython.models.rtm_token_response import RtmTokenResponse
from yaython.models.search_criteria import SearchCriteria
from yaython.models.search_users_request import SearchUsersRequest
from yaython.models.section_navigation import SectionNavigation
from yaython.models.setting import Setting
from yaython.models.settings import Settings
from yaython.models.shareable import Shareable
from yaython.models.shared_url import SharedUrl
from yaython.models.sign_up_sns_info_request import SignUpSnsInfoRequest
from yaython.models.signature_payload import SignaturePayload
from yaython.models.sns_info import SnsInfo
from yaython.models.state_changes import StateChanges
from yaython.models.sticker import Sticker
from yaython.models.sticker_pack import StickerPack
from yaython.models.sticker_packs_response import StickerPacksResponse
from yaython.models.survey import Survey
from yaython.models.survey_choice import SurveyChoice
from yaython.models.swap_dto import SwapDTO
from yaython.models.txn_data import TXNData
from yaython.models.txn_log_data import TXNLogData
from yaython.models.target import Target
from yaython.models.text_translation_response import TextTranslationResponse
from yaython.models.thread_info import ThreadInfo
from yaython.models.timeline_item import TimelineItem
from yaython.models.timeline_page import TimelinePage
from yaython.models.timeline_post import TimelinePost
from yaython.models.timeline_settings import TimelineSettings
from yaython.models.title import Title
from yaython.models.token_dto import TokenDTO
from yaython.models.token_response import TokenResponse
from yaython.models.top_campaign_user_dto import TopCampaignUserDTO
from yaython.models.total_chat_request_data import TotalChatRequestData
from yaython.models.total_chat_request_response import TotalChatRequestResponse
from yaython.models.transaction_detail import TransactionDetail
from yaython.models.transaction_gift_received import TransactionGiftReceived
from yaython.models.transaction_gift_received_item import TransactionGiftReceivedItem
from yaython.models.transaction_history import TransactionHistory
from yaython.models.trust_score import TrustScore
from yaython.models.two_fa_status_response import TwoFAStatusResponse
from yaython.models.two_fa_auth_required_dto import TwoFaAuthRequiredDTO
from yaython.models.two_step_auth_enabled import TwoStepAuthEnabled
from yaython.models.two_step_auth_enabled_response import TwoStepAuthEnabledResponse
from yaython.models.two_step_auth_request_info import TwoStepAuthRequestInfo
from yaython.models.two_step_auth_request_info_response import TwoStepAuthRequestInfoResponse
from yaython.models.type import Type
from yaython.models.unavailable_root_post import UnavailableRootPost
from yaython.models.unread_status_response import UnreadStatusResponse
from yaython.models.unsubscribed_data import UnsubscribedData
from yaython.models.upload_contacts_request import UploadContactsRequest
from yaython.models.user import User
from yaython.models.user_auth import UserAuth
from yaython.models.user_campaign import UserCampaign
from yaython.models.user_custom_definitions_response import UserCustomDefinitionsResponse
from yaython.models.user_dto import UserDTO
from yaython.models.user_email_response import UserEmailResponse
from yaython.models.user_external_wallet_address_dto import UserExternalWalletAddressDTO
from yaython.models.user_interests_response import UserInterestsResponse
from yaython.models.user_muted import UserMuted
from yaython.models.user_rank import UserRank
from yaython.models.user_reputations import UserReputations
from yaython.models.user_response import UserResponse
from yaython.models.user_search_filter import UserSearchFilter
from yaython.models.user_search_query import UserSearchQuery
from yaython.models.user_search_scope import UserSearchScope
from yaython.models.user_setting import UserSetting
from yaython.models.user_timestamp_response import UserTimestampResponse
from yaython.models.user_user_dto import UserUserDTO
from yaython.models.user_wrapper import UserWrapper
from yaython.models.users_by_timestamp_response import UsersByTimestampResponse
from yaython.models.users_response import UsersResponse
from yaython.models.validation_post_response import ValidationPostResponse
from yaython.models.verify_device_response import VerifyDeviceResponse
from yaython.models.video import Video
from yaython.models.video_processed_data import VideoProcessedData
from yaython.models.vote_survey_response import VoteSurveyResponse
from yaython.models.walkthrough import Walkthrough
from yaython.models.wallet_presigned_url_response import WalletPresignedUrlResponse
from yaython.models.wallet_response import WalletResponse
from yaython.models.web3_bag import Web3Bag
from yaython.models.web3_empl_exchange_quota_response import Web3EmplExchangeQuotaResponse
from yaython.models.web3_empl_token_exchange_conversion_and_fee_dto import Web3EmplTokenExchangeConversionAndFeeDTO
from yaython.models.web3_empl_token_exchange_conversion_and_fee_response import Web3EmplTokenExchangeConversionAndFeeResponse
from yaython.models.web3_empl_withdrawal_token_dto import Web3EmplWithdrawalTokenDTO
from yaython.models.web3_empl_withdrawal_tokens_dto import Web3EmplWithdrawalTokensDTO
from yaython.models.web3_empl_withdrawal_tokens_response import Web3EmplWithdrawalTokensResponse
from yaython.models.web3_expiring_empl import Web3ExpiringEmpl
from yaython.models.web3_expiring_empl_expired_empl import Web3ExpiringEmplExpiredEmpl
from yaython.models.web3_features_response import Web3FeaturesResponse
from yaython.models.web3_nft_collection_item_dto import Web3NftCollectionItemDTO
from yaython.models.web3_nft_collection_items_response import Web3NftCollectionItemsResponse
from yaython.models.web3_nft_info_dto import Web3NftInfoDTO
from yaython.models.web3_nft_infos_dto import Web3NftInfosDTO
from yaython.models.web3_token_info_dto import Web3TokenInfoDTO
from yaython.models.web3_token_infos_dto import Web3TokenInfosDTO
from yaython.models.web3_transaction_detail import Web3TransactionDetail
from yaython.models.web3_wallet_block_chain_network import Web3WalletBlockChainNetwork
from yaython.models.web3_wallet_block_store_entry import Web3WalletBlockStoreEntry
from yaython.models.web3_wallet_block_store_item import Web3WalletBlockStoreItem
from yaython.models.web3_wallet_daily_quest import Web3WalletDailyQuest
from yaython.models.web3_wallet_empl_expiring import Web3WalletEmplExpiring
from yaython.models.web3_wallet_empl_expiring_list import Web3WalletEmplExpiringList
from yaython.models.web3_wallet_external_wallet import Web3WalletExternalWallet
from yaython.models.web3_wallet_gas_fee import Web3WalletGasFee
from yaython.models.web3_wallet_gas_percent import Web3WalletGasPercent
from yaython.models.web3_wallet_local_history_transaction import Web3WalletLocalHistoryTransaction
from yaython.models.web3_wallet_optimistic_sent_item import Web3WalletOptimisticSentItem
from yaython.models.web3_wallet_pre_sign import Web3WalletPreSign
from yaython.models.web3_wallet_pre_sign_approve import Web3WalletPreSignApprove
from yaython.models.web3_wallet_pre_sign_approve_bc_network_data import Web3WalletPreSignApproveBCNetworkData
from yaython.models.web3_wallet_receipt import Web3WalletReceipt
from yaython.models.web3_wallet_transaction_history import Web3WalletTransactionHistory
from yaython.models.web3_wallet_transaction_history_asset_info import Web3WalletTransactionHistoryAssetInfo
from yaython.models.web3_wallet_transaction_history_header import Web3WalletTransactionHistoryHeader
from yaython.models.web3_wallet_user_status_details import Web3WalletUserStatusDetails
from yaython.models.web_socket_interactor import WebSocketInteractor
from yaython.models.web_socket_token_response import WebSocketTokenResponse
from yaython.models.withdraw import Withdraw
from yaython.models.yay_points import YayPoints

# ---------------------------------------------------------------------------
# Public surface (hand-written client layer). Re-exported at the package
# top level so `import yaython; yaython.Client(...)` works, matching the
# TypeScript entry point and the Go root package.
# ---------------------------------------------------------------------------
from yaython.client import Client
from yaython.hooks import Hooks

Yaython = Client
from yaython.API.auth import login_with_email
from yaython.tokens import Tokens, empty_tokens
from yaython.session import (
    Session,
    SessionStore,
    MemorySessionStore,
    NoSessionError,
    SessionSaveFailed,
    new_memory_store,
)
from yaython.session_file import FileSessionStore
from yaython.errors import (
    APIError,
    ErrorResponse,
    error_response_of,
    code_of,
    as_api_error,
)
from yaython._error_codes import *  # noqa: F401,F403
from yaython._config import (
    DEFAULT_API_KEY,
    DEFAULT_API_VERSION_KEY,
    DEFAULT_API_VERSION_NAME,
    DEFAULT_APP_VERSION,
    DEFAULT_BASE_URL,
    DEFAULT_CASSANDRA_BASE_URL,
    DEFAULT_EVENT_STREAM_URL,
    MEDIA_CDN_BASE,
    media_url,
)
from yaython.signing import (
    SignedInfo,
    generate_signed_info_at,
    generate_signed_version,
    generate_x_jwt,
)
from yaython.retry import RetryPolicy, DEFAULT_RETRY_POLICY
from yaython.API.upload import (
    Upload,
    UploadCategory,
    MAX_IMAGES_PER_UPLOAD,
    MAX_REPORT_IMAGES_PER_UPLOAD,
)
from yaython.event_stream import (
    Event,
    NewMessageEvent,
    VideoProcessedEvent,
    ChatDeletedEvent,
    TotalChatRequestEvent,
    UnsubscribedEvent,
    GroupUpdatedEvent,
    CallFinishedEvent,
    RawEvent,
    Channel,
    chat_room_channel,
    messages_channel,
    group_updates_channel,
    group_posts_channel,
    ReconnectPolicy,
    EventStreamOptions,
    Subscription,
    EventStream,
)

from yaython.sync import Yay


def _install_legacy_api_names():
    """Keep 2.4 imports bound to the same classes on case-sensitive systems."""
    import sys

    aliases = {"api": API}
    for name in ("api_client", "api_response", "rest", "_host_routes", "_facade",
                 "services", "transport", "auth", "upload"):
        aliases[name] = getattr(API, name)
    globals().update(aliases)
    for name, module in aliases.items():
        prefix = f"{__name__}.{name}"
        sys.modules[prefix] = module
        for child in vars(module).values():
            if isinstance(child, type(sys)) and child.__name__.startswith(module.__name__ + "."):
                sys.modules[prefix + child.__name__[len(module.__name__):]] = child


_install_legacy_api_names()
del _install_legacy_api_names
