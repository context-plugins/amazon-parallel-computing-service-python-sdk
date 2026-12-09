from .create_cluster_error import CreateClusterErrorBody, create_cluster_error_mapper
from .create_compute_node_group_error import CreateComputeNodeGroupErrorBody, create_compute_node_group_error_mapper
from .create_queue_error import CreateQueueErrorBody, create_queue_error_mapper
from .delete_cluster_error import DeleteClusterErrorBody, delete_cluster_error_mapper
from .delete_compute_node_group_error import DeleteComputeNodeGroupErrorBody, delete_compute_node_group_error_mapper
from .delete_queue_error import DeleteQueueErrorBody, delete_queue_error_mapper
from .get_cluster_error import GetClusterErrorBody, get_cluster_error_mapper
from .get_compute_node_group_error import GetComputeNodeGroupErrorBody, get_compute_node_group_error_mapper
from .get_queue_error import GetQueueErrorBody, get_queue_error_mapper
from .list_clusters_error import ListClustersErrorBody, list_clusters_error_mapper
from .list_compute_node_groups_error import ListComputeNodeGroupsErrorBody, list_compute_node_groups_error_mapper
from .list_queues_error import ListQueuesErrorBody, list_queues_error_mapper
from .list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from .register_compute_node_group_instance_error import (
    RegisterComputeNodeGroupInstanceErrorBody,
    register_compute_node_group_instance_error_mapper,
)
from .tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from .untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from .update_cluster_error import UpdateClusterErrorBody, update_cluster_error_mapper
from .update_compute_node_group_error import UpdateComputeNodeGroupErrorBody, update_compute_node_group_error_mapper
from .update_queue_error import UpdateQueueErrorBody, update_queue_error_mapper

__all__ = [
    "CreateClusterErrorBody",
    "CreateComputeNodeGroupErrorBody",
    "CreateQueueErrorBody",
    "DeleteClusterErrorBody",
    "DeleteComputeNodeGroupErrorBody",
    "DeleteQueueErrorBody",
    "GetClusterErrorBody",
    "GetComputeNodeGroupErrorBody",
    "GetQueueErrorBody",
    "ListClustersErrorBody",
    "ListComputeNodeGroupsErrorBody",
    "ListQueuesErrorBody",
    "ListTagsForResourceErrorBody",
    "RegisterComputeNodeGroupInstanceErrorBody",
    "TagResourceErrorBody",
    "UntagResourceErrorBody",
    "UpdateClusterErrorBody",
    "UpdateComputeNodeGroupErrorBody",
    "UpdateQueueErrorBody",
    "create_cluster_error_mapper",
    "create_compute_node_group_error_mapper",
    "create_queue_error_mapper",
    "delete_cluster_error_mapper",
    "delete_compute_node_group_error_mapper",
    "delete_queue_error_mapper",
    "get_cluster_error_mapper",
    "get_compute_node_group_error_mapper",
    "get_queue_error_mapper",
    "list_clusters_error_mapper",
    "list_compute_node_groups_error_mapper",
    "list_queues_error_mapper",
    "list_tags_for_resource_error_mapper",
    "register_compute_node_group_instance_error_mapper",
    "tag_resource_error_mapper",
    "untag_resource_error_mapper",
    "update_cluster_error_mapper",
    "update_compute_node_group_error_mapper",
    "update_queue_error_mapper",
]
