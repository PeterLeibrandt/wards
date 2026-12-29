import { C } from "./colours.js";

const TONES = {
  blue: [C.blue, C.blueBg], green: [C.green, C.greenBg], amber: [C.amber, C.amberBg],
  red: [C.red, C.redBg], purple: [C.purple, C.purpleBg], plain: [C.sub, C.bg],
};

export function Badge({ tone = "plain", children }) {
  const [color, background] = TONES[tone];
  return <span style={{ display: "inline-block", fontSize: 11, fontWeight: 600, padding: "2px 8px", borderRadius: 5, color, background, whiteSpace: "nowrap" }}>{children}</span>;
}
