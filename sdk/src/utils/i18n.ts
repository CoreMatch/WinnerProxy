import { useTranslation } from 'react-i18next';
import i18n from '../../../../../i18n';
import en from '../locales/en.json';
import zhCN from '../locales/zh-CN.json';

const namespace = 'sdk-winnerproxy';

// The host loads the SDK route lazily. Register its bundles before the first render.
i18n.addResourceBundle('en', namespace, en);
i18n.addResourceBundle('zh-CN', namespace, zhCN);

export function useSdkTranslation() {
  return useTranslation(namespace);
}
