"""مولّد تلقائياً — مكتبة pydgraph لـ APL.

مكتبة pydgraph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydgraph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDGRAPH_FUNCS = {
    "بيدجراف_اسينك_تكسن_اسينك_تكسن": "pydgraph.async_txn.AsyncTxn",
    "بيدجراف_اسينك_تكسن_اسينك_تكسن_إنشاء_ريكويست": "pydgraph.async_txn.AsyncTxn.create_request",
    "بيدجراف_اسينك_تكسن_اسينك_تكسن_إنشاء_موتاتيون": "pydgraph.async_txn.AsyncTxn.create_mutation",
    "بيدجراف_اسينك_تكسن_اسينك_تكسن_تجاهل": "pydgraph.async_txn.AsyncTxn.discard",
    "بيدجراف_اسينك_تكسن_اسينك_تكسن_دو_ريكويست": "pydgraph.async_txn.AsyncTxn.do_request",
    "بيدجراف_اسينك_تكسن_اسينك_تكسن_كوميت": "pydgraph.async_txn.AsyncTxn.commit",
    "بيدجراف_اسينك_تكسن_اسينك_تكسن_كويري": "pydgraph.async_txn.AsyncTxn.query",
    "بيدجراف_اسينك_تكسن_اسينك_تكسن_موتات": "pydgraph.async_txn.AsyncTxn.mutate",
    "بيدجراف_اسينك_تكسن_اسينك_تكسن_ميرج_كونتيكست": "pydgraph.async_txn.AsyncTxn.merge_context",
    "بيدجراف_اسينك_كلينت_اسينك_افتح": "pydgraph.async_client.async_open",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت": "pydgraph.async_client.AsyncDgraphClient",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت_أضف_لوجين_ميتاداتا": "pydgraph.async_client.AsyncDgraphClient.add_login_metadata",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت_أغلق": "pydgraph.async_client.AsyncDgraphClient.close",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت_أي_كلينت": "pydgraph.async_client.AsyncDgraphClient.any_client",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت_إعادة_محاولة_لوجين": "pydgraph.async_client.AsyncDgraphClient.retry_login",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت_التير": "pydgraph.async_client.AsyncDgraphClient.alter",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت_تشيك_فيرسيون": "pydgraph.async_client.AsyncDgraphClient.check_version",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت_تكسن": "pydgraph.async_client.AsyncDgraphClient.txn",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت_لوجين": "pydgraph.async_client.AsyncDgraphClient.login",
    "بيدجراف_اسينك_كلينت_اسينك_دجراف_كلينت_لوجين_ينتو_ناميسباك": "pydgraph.async_client.AsyncDgraphClient.login_into_namespace",
    "بيدجراف_اسينك_كلينت_ستوب_اسينك_دجراف_كلينت_ستوب": "pydgraph.async_client_stub.AsyncDgraphClientStub",
    "بيدجراف_اسينك_كلينت_ستوب_اسينك_دجراف_كلينت_ستوب_أغلق": "pydgraph.async_client_stub.AsyncDgraphClientStub.close",
    "بيدجراف_اسينك_كلينت_ستوب_اسينك_دجراف_كلينت_ستوب_التير": "pydgraph.async_client_stub.AsyncDgraphClientStub.alter",
    "بيدجراف_اسينك_كلينت_ستوب_اسينك_دجراف_كلينت_ستوب_بارس_هوست": "pydgraph.async_client_stub.AsyncDgraphClientStub.parse_host",
    "بيدجراف_اسينك_كلينت_ستوب_اسينك_دجراف_كلينت_ستوب_تشيك_فيرسيون": "pydgraph.async_client_stub.AsyncDgraphClientStub.check_version",
    "بيدجراف_اسينك_كلينت_ستوب_اسينك_دجراف_كلينت_ستوب_فروم_كلاود": "pydgraph.async_client_stub.AsyncDgraphClientStub.from_cloud",
    "بيدجراف_اسينك_كلينت_ستوب_اسينك_دجراف_كلينت_ستوب_كوميت_ور_ابورت": "pydgraph.async_client_stub.AsyncDgraphClientStub.commit_or_abort",
    "بيدجراف_اسينك_كلينت_ستوب_اسينك_دجراف_كلينت_ستوب_كويري": "pydgraph.async_client_stub.AsyncDgraphClientStub.query",
    "بيدجراف_اسينك_كلينت_ستوب_اسينك_دجراف_كلينت_ستوب_لوجين": "pydgraph.async_client_stub.AsyncDgraphClientStub.login",
    "بيدجراف_بروتو_ابي_ب_2_جربك_أضف_دجراف_سيرفيسير_إلى_سيرفير": "pydgraph.proto.api_pb2_grpc.add_DgraphServicer_to_server",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف": "pydgraph.proto.api_pb2_grpc.Dgraph",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_أسقط_ناميسباك": "pydgraph.proto.api_pb2_grpc.Dgraph.DropNamespace",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_إنشاء_ناميسباك": "pydgraph.proto.api_pb2_grpc.Dgraph.CreateNamespace",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_التير": "pydgraph.proto.api_pb2_grpc.Dgraph.Alter",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_الوكات_I_دس": "pydgraph.proto.api_pb2_grpc.Dgraph.AllocateIDs",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_تدفق_يكست_سنابشوت": "pydgraph.proto.api_pb2_grpc.Dgraph.StreamExtSnapshot",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_تشيك_فيرسيون": "pydgraph.proto.api_pb2_grpc.Dgraph.CheckVersion",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_حدّث_يكست_سنابشوت_ستريمينج_حالة": "pydgraph.proto.api_pb2_grpc.Dgraph.UpdateExtSnapshotStreamingState",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_ستوب": "pydgraph.proto.api_pb2_grpc.DgraphStub",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير": "pydgraph.proto.api_pb2_grpc.DgraphServicer",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_أسقط_ناميسباك": "pydgraph.proto.api_pb2_grpc.DgraphServicer.DropNamespace",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_إنشاء_ناميسباك": "pydgraph.proto.api_pb2_grpc.DgraphServicer.CreateNamespace",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_التير": "pydgraph.proto.api_pb2_grpc.DgraphServicer.Alter",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_الوكات_I_دس": "pydgraph.proto.api_pb2_grpc.DgraphServicer.AllocateIDs",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_تدفق_يكست_سنابشوت": "pydgraph.proto.api_pb2_grpc.DgraphServicer.StreamExtSnapshot",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_تشيك_فيرسيون": "pydgraph.proto.api_pb2_grpc.DgraphServicer.CheckVersion",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_حدّث_يكست_سنابشوت_ستريمينج_حالة": "pydgraph.proto.api_pb2_grpc.DgraphServicer.UpdateExtSnapshotStreamingState",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_شغّل_DQL": "pydgraph.proto.api_pb2_grpc.DgraphServicer.RunDQL",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_قائمة_ناميسباسيس": "pydgraph.proto.api_pb2_grpc.DgraphServicer.ListNamespaces",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_كوميت_ور_ابورت": "pydgraph.proto.api_pb2_grpc.DgraphServicer.CommitOrAbort",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_كويري": "pydgraph.proto.api_pb2_grpc.DgraphServicer.Query",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_سيرفيسير_لوجين": "pydgraph.proto.api_pb2_grpc.DgraphServicer.Login",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_شغّل_DQL": "pydgraph.proto.api_pb2_grpc.Dgraph.RunDQL",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_قائمة_ناميسباسيس": "pydgraph.proto.api_pb2_grpc.Dgraph.ListNamespaces",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_كوميت_ور_ابورت": "pydgraph.proto.api_pb2_grpc.Dgraph.CommitOrAbort",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_كويري": "pydgraph.proto.api_pb2_grpc.Dgraph.Query",
    "بيدجراف_بروتو_ابي_ب_2_جربك_دجراف_لوجين": "pydgraph.proto.api_pb2_grpc.Dgraph.Login",
    "بيدجراف_تكسن_تكسن": "pydgraph.txn.Txn",
    "بيدجراف_تكسن_تكسن_إعادة_محاولة_لوجين": "pydgraph.txn.Txn.retry_login",
    "بيدجراف_تكسن_تكسن_إنشاء_ريكويست": "pydgraph.txn.Txn.create_request",
    "بيدجراف_تكسن_تكسن_إنشاء_موتاتيون": "pydgraph.txn.Txn.create_mutation",
    "بيدجراف_تكسن_تكسن_اسينك_دو_ريكويست": "pydgraph.txn.Txn.async_do_request",
    "بيدجراف_تكسن_تكسن_اسينك_كويري": "pydgraph.txn.Txn.async_query",
    "بيدجراف_تكسن_تكسن_اسينك_موتات": "pydgraph.txn.Txn.async_mutate",
    "بيدجراف_تكسن_تكسن_تجاهل": "pydgraph.txn.Txn.discard",
    "بيدجراف_تكسن_تكسن_دو_ريكويست": "pydgraph.txn.Txn.do_request",
    "بيدجراف_تكسن_تكسن_كوميت": "pydgraph.txn.Txn.commit",
    "بيدجراف_تكسن_تكسن_كويري": "pydgraph.txn.Txn.query",
    "بيدجراف_تكسن_تكسن_موتات": "pydgraph.txn.Txn.mutate",
    "بيدجراف_تكسن_تكسن_ميرج_كونتيكست": "pydgraph.txn.Txn.merge_context",
    "بيدجراف_تكسن_تكسن_هاندل_كويري_فوتور": "pydgraph.txn.Txn.handle_query_future",
    "بيدجراف_تكسن_تكسن_هاندل_موتات_فوتور": "pydgraph.txn.Txn.handle_mutate_future",
    "بيدجراف_كلينت_افتح": "pydgraph.client.open",
    "بيدجراف_كلينت_دجراف_كلينت": "pydgraph.client.DgraphClient",
    "بيدجراف_كلينت_دجراف_كلينت_أسقط_بيانات": "pydgraph.client.DgraphClient.drop_data",
    "بيدجراف_كلينت_دجراف_كلينت_أسقط_كل": "pydgraph.client.DgraphClient.drop_all",
    "بيدجراف_كلينت_دجراف_كلينت_أسقط_محمول": "pydgraph.client.DgraphClient.drop_predicate",
    "بيدجراف_كلينت_دجراف_كلينت_أسقط_ناميسباك": "pydgraph.client.DgraphClient.drop_namespace",
    "بيدجراف_كلينت_دجراف_كلينت_أسقط_نوع": "pydgraph.client.DgraphClient.drop_type",
    "بيدجراف_كلينت_دجراف_كلينت_أضف_لوجين_ميتاداتا": "pydgraph.client.DgraphClient.add_login_metadata",
    "بيدجراف_كلينت_دجراف_كلينت_أغلق": "pydgraph.client.DgraphClient.close",
    "بيدجراف_كلينت_دجراف_كلينت_أي_كلينت": "pydgraph.client.DgraphClient.any_client",
    "بيدجراف_كلينت_دجراف_كلينت_إعادة_محاولة_لوجين": "pydgraph.client.DgraphClient.retry_login",
    "بيدجراف_كلينت_دجراف_كلينت_إنشاء_ناميسباك": "pydgraph.client.DgraphClient.create_namespace",
    "بيدجراف_كلينت_دجراف_كلينت_اسينك_التير": "pydgraph.client.DgraphClient.async_alter",
    "بيدجراف_كلينت_دجراف_كلينت_التير": "pydgraph.client.DgraphClient.alter",
    "بيدجراف_كلينت_دجراف_كلينت_الوكات_تيميستامبس": "pydgraph.client.DgraphClient.allocate_timestamps",
    "بيدجراف_كلينت_دجراف_كلينت_الوكات_ناميسباسيس": "pydgraph.client.DgraphClient.allocate_namespaces",
    "بيدجراف_كلينت_دجراف_كلينت_الوكات_ويدس": "pydgraph.client.DgraphClient.allocate_uids",
    "بيدجراف_كلينت_دجراف_كلينت_بداية": "pydgraph.client.DgraphClient.begin",
    "بيدجراف_كلينت_دجراف_كلينت_تشيك_فيرسيون": "pydgraph.client.DgraphClient.check_version",
    "بيدجراف_كلينت_دجراف_كلينت_تكسن": "pydgraph.client.DgraphClient.txn",
    "بيدجراف_كلينت_دجراف_كلينت_شغّل_دقل": "pydgraph.client.DgraphClient.run_dql",
    "بيدجراف_كلينت_دجراف_كلينت_شغّل_دقل_ويث_فارس": "pydgraph.client.DgraphClient.run_dql_with_vars",
    "بيدجراف_كلينت_دجراف_كلينت_ضبط_ستشيما": "pydgraph.client.DgraphClient.set_schema",
    "بيدجراف_كلينت_دجراف_كلينت_قائمة_ناميسباسيس": "pydgraph.client.DgraphClient.list_namespaces",
    "بيدجراف_كلينت_دجراف_كلينت_لوجين": "pydgraph.client.DgraphClient.login",
    "بيدجراف_كلينت_دجراف_كلينت_لوجين_ينتو_ناميسباك": "pydgraph.client.DgraphClient.login_into_namespace",
    "بيدجراف_كلينت_دجراف_كلينت_هاندل_التير_فوتور": "pydgraph.client.DgraphClient.handle_alter_future",
    "بيدجراف_كونفيرت_يكستراكت_قاموس": "pydgraph.convert.extract_dict",
    "بيدجراف_وتيل_هل_ابورتيد_خطأ": "pydgraph.util.is_aborted_error",
    "بيدجراف_وتيل_هل_جوت_منتهي": "pydgraph.util.is_jwt_expired",
    "بيدجراف_وتيل_هل_ريتريابل_خطأ": "pydgraph.util.is_retriable_error",
    "بيدجراف_وتيل_هل_كونيكتيون_خطأ": "pydgraph.util.is_connection_error",
    "بيدجراف_وتيل_هل_نص": "pydgraph.util.is_string",
    "بيدجراف_يرورس_ابورتيد_خطأ": "pydgraph.errors.AbortedError",
    "بيدجراف_يرورس_ترانساكتيون_خطأ": "pydgraph.errors.TransactionError",
    "بيدجراف_يرورس_ريتريابل_خطأ": "pydgraph.errors.RetriableError",
    "بيدجراف_يرورس_كونيكتيون_خطأ": "pydgraph.errors.ConnectionError",
}

PYDGRAPH_CONSTS = {
    "بيدجراف_اسينك_تكسن_فيرسيون": "pydgraph.async_txn.VERSION",
    "بيدجراف_اسينك_كلينت_ستوب_فيرسيون": "pydgraph.async_client_stub.VERSION",
    "بيدجراف_اسينك_كلينت_فيرسيون": "pydgraph.async_client.VERSION",
    "بيدجراف_بروتو_ابي_ب_2_NS": "pydgraph.proto.api_pb2.NS",
    "بيدجراف_بروتو_ابي_ب_2_TS": "pydgraph.proto.api_pb2.TS",
    "بيدجراف_بروتو_ابي_ب_2_UID": "pydgraph.proto.api_pb2.UID",
    "بيدجراف_بروتو_ابي_ب_2_جربك_GRPC_جينيراتيد_فيرسيون": "pydgraph.proto.api_pb2_grpc.GRPC_GENERATED_VERSION",
    "بيدجراف_بروتو_ابي_ب_2_جربك_GRPC_فيرسيون": "pydgraph.proto.api_pb2_grpc.GRPC_VERSION",
    "بيدجراف_تكسن_TYPE_تشيكينج": "pydgraph.txn.TYPE_CHECKING",
    "بيدجراف_تكسن_فيرسيون": "pydgraph.txn.VERSION",
    "بيدجراف_كلينت_TYPE_تشيكينج": "pydgraph.client.TYPE_CHECKING",
    "بيدجراف_كلينت_فيرسيون": "pydgraph.client.VERSION",
    "بيدجراف_ميتا_فيرسيون": "pydgraph.meta.VERSION",
    "بيدجراف_وتيل_فيرسيون": "pydgraph.util.VERSION",
    "بيدجراف_يرورس_فيرسيون": "pydgraph.errors.VERSION",
}

IMPORT_MODULES = ['pydgraph', 'pydgraph.async_client', 'pydgraph.async_client_stub', 'pydgraph.async_txn', 'pydgraph.client', 'pydgraph.client_stub', 'pydgraph.convert', 'pydgraph.errors', 'pydgraph.meta', 'pydgraph.proto.api_pb2', 'pydgraph.proto.api_pb2_grpc', 'pydgraph.retry', 'pydgraph.txn', 'pydgraph.util']
IMPORT_CHECK = r"(?<![\w.])(?:pydgraph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDGRAPH_HELP = [
    "# pydgraph - مكتبة pydgraph للغة APL",
]

_PYDGRAPH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydgraph_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDGRAPH_CONSTS:
        return PYDGRAPH_CONSTS[word]
    if word in PYDGRAPH_FUNCS:
        return PYDGRAPH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDGRAPH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDGRAPH_TOKEN.sub(_pydgraph_replace, text)
